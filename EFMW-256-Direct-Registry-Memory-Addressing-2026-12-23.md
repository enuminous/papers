# EFMW-256: Direct-Registry Memory Addressing
## A Proposal for 256-Bit Object-Identified Memory Without Paging

**Matthew Chenoweth Wright — Monolithic LLC — 23 December 2026**

**Status:** Architectural proposal. No RTL implementation, FPGA synthesis, benchmark, security proof, or silicon validation is claimed. All performance and scalability properties remain hypotheses until measured.

## Abstract

This paper proposes EFMW-256 Direct-Registry Memory Architecture (DRMA): a hardware memory model in which a 256-bit logical address identifies a registered memory object, and an authoritative registry resolves that identity to a hardware location and access policy. The proposal deliberately excludes paging: there are no page tables, page-sized virtual-to-physical mappings, demand-page faults, or page migration as part of the address-resolution mechanism. An access is admitted by resolving a registered identity and checking its current generation, extent, permissions, and integrity state before issuing the corresponding physical memory operation.

The central design separation is between **identity**, **location**, and **authority**. A logical address can remain stable while its physical binding changes under an explicit registry operation; permissions can be changed or revoked without redefining the object's identity. The 256-bit width supplies a large sparse namespace, not a claim that (2^{256}) physical locations exist or are provisioned. The registry is the authoritative naming and binding mechanism. Hardware-resident caches may accelerate registry reads, but a cache miss must consult the registry; it must never trigger paging or silently invent a binding.

The paper defines a candidate address encoding, registry record, access protocol, concurrency and revocation requirements, fault semantics, threat model, implementation options, evaluation plan, and formal verification obligations. It identifies unresolved tradeoffs, particularly registry lookup latency, registry integrity, atomic updates, distributed consistency, and the distinction between a stable name and a stable physical location.

## 1. Motivation and scope

Conventional address spaces commonly combine several concerns: numerical location, process-relative naming, translation, protection, and allocation policy. Paging provides useful mechanisms for sparse virtual address spaces and memory overcommit, but it is not the only possible way to organize memory identity and access.

DRMA explores a different contract:

1. A 256-bit address is a logical identity in a registered namespace.
2. The registry contains the authoritative binding from that identity to a hardware-backed memory object or region.
3. Hardware validates the binding and access authority before the memory operation is issued.
4. The system does not resolve absent objects by loading or creating pages.
5. An unregistered or revoked identity fails explicitly; it does not fall through to an unrelated physical address.

The intended benefit is precision in the semantics of memory access: the system can state which object was addressed, which physical target was selected, what extent was authorized, which generation was current, and why the operation was admitted or rejected.

This proposal does **not** claim that 256-bit addresses alone create precision, safety, or extraordinary performance. Those properties depend on registry design, atomicity, metadata integrity, hardware enforcement, and verified implementation.

### 1.1 Non-goals

The initial architecture does not attempt to:

- provide demand paging, page replacement, or page migration;
- guarantee that every logical address is permanently backed by physical storage;
- make all memory physically contiguous;
- eliminate allocation, reclamation, or fragmentation;
- guarantee constant-time registry lookup;
- establish cryptographic security merely by using a wide address;
- replace caches, DRAM controllers, coherence protocols, or DMA infrastructure;
- claim that all distributed registry designs are equivalent or equally performant.

## 2. Architectural principles

### 2.1 Identity is not location

Let (ain{0,1}^{256}) be a logical address. It names a registered object or region. Let (L(a,t)) denote the physical binding at time (t). The registry may change (L) through an explicit, serialized binding update while preserving (a), subject to the object's lifetime and policy.

The identity is therefore not a physical byte address. A physical location is a registry-controlled attribute of the identified object.

### 2.2 Authority is not identity

An object's name does not, by itself, grant access. Authority is checked separately. A caller may know an address and still lack read, write, execute, or atomic permission.

### 2.3 No paging fallback

If an address is not registered, the access is rejected. If its binding is unavailable, the access returns a defined unavailable or fault result. No page is fetched, allocated, migrated, or substituted as a side effect of lookup.

### 2.4 Registry cache is not a page table

A hardware cache of registry entries may be used to reduce lookup latency. It is a cache of authoritative identity-to-binding records, not a cache of page translations. A miss consults the authoritative registry. It does not trigger page-in, page-out, or page-granular relocation.

### 2.5 Precision must be observable

The implementation should expose structured access outcomes: admitted, unregistered, stale generation, out of bounds, unauthorized, revoked, binding unavailable, integrity failure, or concurrency conflict. The fault taxonomy is part of the architecture, not merely diagnostic text.

## 3. Candidate 256-bit address format

A first candidate uses four 64-bit fields:

| Field | Width | Proposed meaning |
|---|---:|---|
| Domain | 64 bits | Namespace or authority domain |
| Object | 64 bits | Object identifier within the domain |
| Generation | 64 bits | Lifetime/version discriminator |
| Offset | 64 bits | Byte or implementation-defined unit offset |
| **Total** | **256 bits** | |

This is a design candidate, not a final encoding. It gives a large namespace and a direct way to reject stale references. A deployment may instead choose a 128-bit or 192-bit object identifier with different field widths, or treat the entire 256-bit value as an opaque registry key. Those alternatives must be compared before freezing an ABI.

The generation field is not a substitute for a correct lifetime protocol. Generation wraparound, reuse, reset, replication, and persistence need explicit rules. The initial specification should prohibit reuse of a generation while any stale reference could remain valid, or define a sufficiently strong epoch and reclamation protocol.

The offset is checked against the registered extent. Arithmetic must be checked for overflow before any physical operation. The implementation must define whether offsets are bytes, words, or typed units; byte offsets are the simplest interoperable initial choice.

## 4. Registry model

The authoritative registry is a set of records indexed by the 256-bit logical identity. A conceptual record is:

| Attribute | Meaning |
|---|---|
| Logical address / object key | Registered identity |
| Generation | Current lifetime discriminator |
| Physical target | Controller, device, bank, base, or hardware endpoint |
| Extent | Authorized size of the object |
| Permissions | Read, write, execute, atomic, and optional delegated capabilities |
| State | Registered, suspended, revoking, revoked, or unavailable |
| Integrity metadata | Record version, checksum/MAC, or protected-storage reference |
| Provenance | Registration authority, origin, and change history reference |
| Concurrency metadata | Version, lock, lease, or atomic update state |

The record format is logical. Physical representation may be SRAM, BRAM, register files, a hardware directory, protected memory, or a distributed set of registries. The format must not imply that the entire registry is resident in a single flat CAM.

### 4.1 Three registry responsibilities

The architecture separates three logical responsibilities, even if they share physical storage:

- **Identity registry:** determines whether the logical identity exists and which object it denotes.
- **Location registry:** identifies the current hardware binding and extent.
- **Authority registry:** determines which operations are permitted and under what conditions.

A single record may combine these fields. The separation is conceptual and supports independent reasoning about identity, binding, and permission updates.

### 4.2 Registry lookup structures

Candidate implementations include:

1. **Fully associative lookup:** parallel comparison against all resident entries. Attractive for small registries; area and power grow with entry count.
2. **Hierarchical exact-key directory:** staged lookup over portions of the key. This is a registry data structure, not paging, provided entries are exact object records and no page mappings or page faults are introduced.
3. **Hash-indexed registry:** bounded or expected lookup with collision handling and integrity checks. Collision resolution must never alias two identities.
4. **Distributed registry:** partitioned ownership across controllers or domains, with an explicit protocol for authoritative resolution and update ordering.

The initial FPGA prototype should compare a small associative registry with a hierarchical or hash-indexed registry. No one structure is assumed to dominate at all scales.

## 5. Access protocol

An access request carries the logical address, operation, width, caller or capability context, and any required ordering attributes.

A candidate protocol is:

1. **Capture:** latch the complete 256-bit address and request metadata.
2. **Resolve:** obtain the exact registry record for the identity.
3. **Check state:** reject unregistered, suspended, revoking, revoked, or unavailable records as specified.
4. **Check generation:** compare the request generation with the current object generation.
5. **Check extent:** verify the complete access interval lies within the object's registered extent. Check arithmetic overflow.
6. **Check authority:** verify the caller may perform the requested operation.
7. **Stabilize binding:** acquire a versioned or otherwise atomic view of the binding and permissions for the duration of the operation.
8. **Issue:** send the physical operation to the identified controller or memory endpoint.
9. **Record outcome:** emit a structured completion or fault record with the relevant provenance reference.

A compact admission predicate is:

[
egin{aligned}
operatorname{Admit}(r) iff {}&
operatorname{Registered}(r.a)\
&land operatorname{StateAllows}(r.a,r.op)\
&land operatorname{GenerationCurrent}(r.a)\
&land operatorname{WithinExtent}(r.a,r.offset,r.length)\
&land operatorname{Authorized}(r.caller,r.a,r.op)\
&land operatorname{BindingStable}(r.a).
end{aligned}
]

Only after the predicate is established may the corresponding memory operation be issued. The predicate is a specification target; the hardware must implement it with atomicity appropriate to the memory consistency model.

### 5.1 Directness and lookup

“Direct access” here means direct registry-mediated access to an explicitly registered object, without paging or page-based virtual-memory translation. It does not mean that a 256-bit key can be converted into an arbitrary physical location without any lookup or binding structure. The registry is the binding authority. A cache can make common resolutions fast, but its correctness must be subordinate to registry versioning and invalidation.

## 6. Binding, allocation, and physical organization

Allocation creates a registry record and assigns a physical extent or hardware endpoint. The allocator may select non-contiguous physical storage if the object representation supports scatter/gather; the initial prototype should prefer one contiguous extent to keep the first correctness argument small.

The system must distinguish:

- **unregistered:** no identity record exists;
- **registered but unbound:** identity exists but no physical target is currently assigned;
- **bound:** identity resolves to a physical target;
- **suspended:** access is temporarily disallowed;
- **revoking:** new operations are blocked while in-flight operations are drained or cancelled;
- **revoked:** the binding and permissions are no longer usable.

If the design requires every registered object to be directly accessible, the specification should disallow the unbound state for ordinary data objects or make it an explicit allocation-only state. It must never disguise an unbound object as a page miss.

## 7. Revocation and temporal correctness

Revocation is a concurrency problem. Clearing a registry entry is not sufficient if an access has already resolved the entry or a cache retains stale authority.

A safe revocation protocol must define:

1. when new accesses stop being admitted;
2. how cached records are invalidated or version-checked;
3. how in-flight accesses are drained, completed, or cancelled;
4. when the physical extent may be reused;
5. when a new generation may be assigned;
6. how revocation completion is acknowledged.

A proposed state transition is:

[
	ext{REGISTERED}ightarrow	ext{REVOKING}ightarrow	ext{REVOKED}.
]

The transition to REVOKING blocks new admission. REVOKED is reached only after the implementation's defined in-flight-operation barrier has completed. Physical reuse must occur only after stale references and outstanding operations can no longer affect the old object.

The generation field helps distinguish lifetimes, but does not replace the barrier or cache-coherence protocol.

## 8. Concurrency and memory ordering

Concurrent registry updates and memory accesses require a defined linearization model. At minimum, the specification must decide:

- whether an access is authorized according to the registry state at request acceptance or at physical issue;
- whether a binding update can race with a resolved access;
- how atomic read-modify-write operations interact with revocation;
- whether registry updates are globally ordered, domain-ordered, or eventually consistent;
- how DMA and other bus masters obtain authority;
- how cache-coherence and memory-ordering rules interact with registry changes.

The first prototype should use a conservative rule: an access obtains a versioned registry snapshot, and the binding cannot be changed or reclaimed until all operations using that snapshot have completed. More aggressive schemes can be evaluated later.

## 9. Fault semantics and provenance

The hardware should return distinct fault codes rather than collapsing all failures into a generic access violation.

| Fault | Meaning |
|---|---|
| UNREGISTERED | No exact registry record |
| STALE_GENERATION | Reference names an obsolete lifetime |
| OUT_OF_BOUNDS | Requested interval exceeds extent |
| UNAUTHORIZED | Caller lacks operation permission |
| REVOKED | Object has been revoked |
| SUSPENDED | Object is temporarily unavailable by policy |
| BINDING_UNAVAILABLE | Registered identity has no usable target |
| INTEGRITY_FAILURE | Registry or protected metadata failed validation |
| UPDATE_CONFLICT | Binding or authority changed during the operation |

A provenance record may include identity, generation, operation, caller identity, registry version, decision code, and a monotonic event sequence. Logging every access may be too expensive; the design should support policy-controlled recording, sampling, counters, and fault-only logging. Provenance claims must state which events are recorded and which are not.

## 10. Security and failure model

The registry is a critical trust boundary. If an attacker can rewrite identity-to-location bindings or authority metadata, the architecture can misdirect otherwise valid requests. The design therefore needs protection for registry storage, update channels, reset state, and cache coherence.

Threats to address include:

- unauthorized registry creation or modification;
- forged or replayed registry updates;
- stale cache entries after revocation;
- identity collision or hash collision mishandling;
- generation reuse and wraparound;
- integer overflow in offset and length calculations;
- time-of-check/time-of-use races;
- malicious DMA or bus masters;
- registry-controller compromise or failure;
- inconsistent replicas in a distributed registry;
- denial of service through registry saturation or lookup contention.

Optional cryptographic authentication can protect registry records or update messages, but it introduces key-management, latency, and recovery requirements. Cryptography is not assumed in the minimal prototype. The first prototype should establish functional correctness and a clear trust boundary before adding cryptographic mechanisms.

## 11. Hardware implementation path

### 11.1 FPGA demonstrator

A first prototype should contain:

- a 256-bit request register and address interface;
- a small exact-key registry in BRAM or distributed registers;
- an allocation and registration control interface;
- a registry lookup engine;
- generation, bounds, and permission checks;
- a physical SRAM/BRAM target;
- explicit fault codes and counters;
- a versioned revocation protocol;
- a reference testbench.

The prototype should initially use one physical extent per object and one memory controller. It should not implement paging, page tables, or demand allocation.

### 11.2 Scaling path

After the small design is correct, evaluate:

- multi-bank and multi-controller bindings;
- registry caches and invalidation;
- hierarchical exact-key lookup;
- multiple requesters and DMA;
- distributed registry ownership;
- persistent registry recovery;
- authenticated metadata;
- atomic object relocation as an explicit registry transaction.

The scaling path must preserve the no-paging contract. Explicit object relocation is a registry-controlled operation, not automatic page migration.

## 12. Performance hypotheses and evaluation

A 256-bit key is wider than conventional physical addresses, and registry lookup adds work. The architecture should not be advertised as faster without measurement. Its possible advantage is stronger semantics and a more expressive address namespace; latency and throughput are empirical questions.

Measure at least:

1. registry hit latency;
2. registry miss latency;
3. throughput under concurrent requests;
4. lookup behavior as entry count increases;
5. area, BRAM, LUT, register, and power estimates;
6. cost of bounds and permission checks;
7. revocation completion latency;
8. stale-reference rejection;
9. fault classification accuracy;
10. impact of provenance recording;
11. behavior under adversarial collisions and update contention.

Baselines should include a conventional physical-address path and, where feasible, a capability or object-reference design. Compare equivalent protection semantics where possible; otherwise report the difference rather than implying a like-for-like result.

The test suite should include unregistered addresses, boundary accesses, overflow attempts, stale generations, revoked objects, permission changes during access, concurrent free/reallocate, and registry corruption. Performance claims should report device, clock, synthesis settings, registry size, workload, warm/cold state, and confidence or repeatability information.

## 13. Formal verification obligations

The architecture is suitable for a layered formal specification. A Lean model can describe the abstract registry and access semantics; RTL properties can then connect the implementation to those semantics.

Candidate obligations:

**O1 — Exact identity.** A successful lookup returns the unique record registered for the complete 256-bit key; no truncated-key alias is permitted.

**O2 — No unregistered access.** If no record exists for an address, no physical memory operation is issued.

**O3 — Bounds safety.** Every admitted interval is contained in the registered extent, with overflow handled as rejection.

**O4 — Authority safety.** An operation is issued only if the relevant caller is authorized for that operation under the binding snapshot used.

**O5 — Generation safety.** A stale generation cannot access a later object's storage.

**O6 — Revocation safety.** After revocation completion, no operation admitted under the revoked authority can subsequently affect the object.

**O7 — Binding consistency.** An operation uses one coherent binding version; it cannot combine location fields from different registry versions.

**O8 — Fault determinism.** Each rejected request yields a defined fault class, with precedence specified for requests violating multiple conditions.

**O9 — No paging.** The design contains no page-table walk, page fault handler, page-in/page-out operation, or implicit page-granular remapping in the address-resolution path.

**O10 — Provenance integrity.** When provenance recording is enabled, each recorded decision corresponds to the request and registry version actually used. This does not imply that every access is recorded unless the configuration says so.

The proof plan should separate abstract semantic theorems, RTL safety properties, and implementation refinement. A Lean theorem about an abstract registry is not evidence that FPGA RTL satisfies it until a refinement argument or equivalent verification evidence is supplied.

## 14. Open design decisions

The following decisions must be settled before freezing the interface:

1. Is the 256-bit key split into four 64-bit fields, or treated as an opaque key?
2. Does one identity name one object, one region, or a family of subobjects?
3. Is physical binding always one contiguous extent in version 1?
4. Is the authoritative registry centralized, partitioned, or replicated?
5. What is the consistency and linearization model for updates?
6. How are in-flight operations drained during revocation?
7. What generation-reuse policy survives reset and persistent restart?
8. Which requesters are in scope: CPU cores, accelerators, DMA, agents, or all bus masters?
9. What is the minimum provenance policy?
10. What latency, throughput, and registry-size targets define a useful prototype?

## 15. Conclusion

EFMW-256 DRMA proposes that memory references be treated as registered object identities with explicit physical bindings and independently enforced authority. Its defining constraint is the absence of paging: unregistered or unavailable identities fail explicitly, and physical binding changes occur only through registry-governed operations.

The 256-bit namespace offers room for large-scale identity and domain separation, but its value is not the raw count of possible addresses. The research opportunity is the hardware contract connecting identity, location, authority, lifetime, and provenance. If implemented correctly, that contract could support highly precise memory operations and explicit failure semantics across conventional and distributed hardware.

The proposal remains unvalidated. The next milestone is a small FPGA demonstrator and a formal abstract model, followed by adversarial correctness tests and measured comparisons. The central claim to test is modest but consequential: **a no-paging, direct-registry architecture can make object identity and access authority explicit at the hardware boundary without requiring the physical memory system to expose a 256-bit data or address bus.**

## References and related work

The proposal is informed by general ideas in capability-based protection, object-capability systems, memory protection, address translation, and hardware coherence. The following references are starting points, not claims that those systems implement this exact architecture:

1. Dennis, J. B., and Van Horn, E. C. (1966). “Programming Semantics for Multiprogrammed Computations.” *Communications of the ACM*, 9(3), 143–155. DOI: [10.1145/365230.365252](https://doi.org/10.1145/365230.365252).
2. Watson, R. N. M., et al. (2015). “CHERI: A Hybrid Capability-System Architecture for Scalable Software Compartmentalization.” *2015 IEEE Symposium on Security and Privacy*. DOI: [10.1109/SP.2015.9](https://doi.org/10.1109/SP.2015.9).
3. Woodruff, J., et al. (2014). “The CHERI Capability Model: Revisiting RISC in an Age of Risk.” *2014 ACM/IEEE International Symposium on Computer Architecture*. DOI: [10.1109/ISCA.2014.6853195](https://doi.org/10.1109/ISCA.2014.6853195).
4. Levy, H. M. (1984). *Capability-Based Computer Systems*. Digital Press. (Book; foundational background on capability architectures.)

These works provide context for protection and capabilities. They do not establish the performance, correctness, or novelty of EFMW-256 DRMA. The references should be independently checked and expanded during a subsequent literature review.
