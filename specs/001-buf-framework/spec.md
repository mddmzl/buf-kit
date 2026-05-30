# Feature Specification: BUF BDD/World URL/Morphism Framework

**Feature Branch**: `001-buf-framework`  
**Created**: 2026-05-30  
**Status**: Draft  
**Input**: User description: "BUF 是一个通过 BDD 描述与用户交互接口，使用世界 URL 标定唯一物理真实和功能，使用态射标定实际功能映射的 vibe coding 框架。优化术语定义和描述；把用户需求风险限定在 BDD；把后端态射功能组织使用工作流构建；把数据多样性、个别分叉、bug 风险限定在态射里，通过多个输入集合、不同映射和处理方法形成通用可扩展态射；生成 spec-kit 和洞察。"

## User Scenarios & Testing

### User Story 1 - 将自然语言需求收束为 BDD (Priority: P1)

产品或业务用户描述一个功能时，BUF 必须先生成 BDD 场景，让用户可见行为、业务验收标准和需求风险被显式记录。

**Why this priority**: 这是 BUF 的入口。如果需求风险没有被 BDD 捕获，后续世界 URL 和态射都会建立在含混语义上。

**Independent Test**: 给定一段自然语言需求，检查输出是否包含 Feature、Scenario、Given、When、Then、需求风险标记和澄清项，并且不包含内部实现细节。

**Acceptance Scenarios**:

1. **Given** 用户描述"审批人提交审批意见后看到成功提示"，**When** BUF 处理该描述，**Then** 系统生成包含前置状态、用户动作和可验证结果的 BDD 场景。
2. **Given** 需求中缺少审批失败时的用户提示，**When** BUF 生成 BDD，**Then** 该缺口被标记为 `NEEDS CLARIFICATION`。
3. **Given** 用户描述中出现"用 Redis 缓存审批状态"，**When** BUF 生成 BDD，**Then** 该实现细节不会进入 BDD 场景正文。

---

### User Story 2 - 为物理真实和功能注册世界 URL (Priority: P1)

架构师需要给 BDD 中出现的稳定名词和功能绑定世界 URL，使不同文档和实现引用同一个身份。

**Why this priority**: 世界 URL 是同构追溯的身份锚点。没有稳定身份，态射和工作流无法可靠组合。

**Independent Test**: 给定 BDD 场景，检查每个稳定物理对象、功能、政策和事件是否绑定 canonical world URL，并能检测重复身份。

**Acceptance Scenarios**:

1. **Given** BDD 中存在"审批实例 A-1001"和"提交审批"，**When** BUF 执行世界 URL 注册，**Then** 生成 `buf://world/workflow/physical/approval/A-1001` 和 `buf://world/workflow/function/submit-approval`。
2. **Given** 两个团队为同一审批功能提交不同世界 URL，**When** 注册中心校验，**Then** 系统提示身份冲突并阻止重复 canonical URL。
3. **Given** 运行时 HTTP 路由发生版本迁移，**When** 查询世界 URL，**Then** canonical identity 保持不变，只更新 runtime projection。

---

### User Story 3 - 用态射承载实际功能映射和数据分叉 (Priority: P1)

后端开发者需要把功能实现定义为态射，显式列出多个输入集合、映射策略、输出集合、错误集合和副作用，使数据多样性和 bug 风险被限制在态射内部。

**Why this priority**: 这是 BUF 区别于普通 BDD 或 API 规范的核心。实现复杂度必须被结构化，而不是散落到代码分支中。

**Independent Test**: 给定一个功能世界 URL，检查是否存在态射定义，且包含 normal、invalid、boundary 输入集合和对应 mapper。

**Acceptance Scenarios**:

1. **Given** 功能世界 URL `buf://world/workflow/function/submit-approval`，**When** BUF 生成态射，**Then** 态射声明输入集合、输出集合、错误集合、mapper、side effects 和 compensation。
2. **Given** 审批输入存在旧状态枚举，**When** 态射处理输入，**Then** 旧状态由 `legacy_status` 输入集合和 mapper 处理，而不是修改 BDD。
3. **Given** 用户无权限提交审批，**When** 态射处理输入，**Then** `invalid_actor` 输入集合返回权限错误且不执行状态写入副作用。

---

### User Story 4 - 用工作流组织后端态射能力 (Priority: P2)

技术负责人需要将多个态射组合成后端工作流，表达顺序、分支、并行和补偿关系。

**Why this priority**: 单个态射只能表达局部能力，真实功能需要通过工作流组织和治理。

**Independent Test**: 给定 BDD 的 When 动作和功能世界 URL，检查是否生成 workflow，并且每个节点都引用一个态射。

**Acceptance Scenarios**:

1. **Given** BDD 动作"提交审批意见"，**When** BUF 构建后端 workflow，**Then** 工作流包含 `validateActor -> loadApproval -> normalizeInput -> applyPolicy -> persistStatus -> emitAuditEvent`。
2. **Given** `persistStatus` 成功但 `emitAuditEvent` 失败，**When** 工作流执行补偿，**Then** 系统按定义的补偿策略处理审计事件失败。
3. **Given** 工作流中某节点没有态射引用，**When** 质量门禁运行，**Then** `Workflow Composition Gate` 失败。

---

### User Story 5 - 生成 spec-kit 风格 artifacts (Priority: P2)

团队需要把 BUF 规范落到 spec-kit 结构中，使 AI coding agent 先读 constitution、spec、plan、contracts 和 tasks，再实现代码。

**Why this priority**: spec-kit 结构能把 vibe coding 从“直接生成代码”转为“规格驱动实现”。

**Independent Test**: 检查仓库中是否存在 `.specify/memory/constitution.md` 和 `specs/001-buf-framework/` 下的 spec、plan、data-model、contracts、quickstart、tasks。

**Acceptance Scenarios**:

1. **Given** 团队开始实现 BUF，**When** agent 读取 spec-kit artifacts，**Then** 它能看到 BUF 宪法、用户故事、技术计划、实体模型、契约和任务顺序。
2. **Given** 某计划未覆盖 Morphism Coverage Gate，**When** 执行 constitution check，**Then** 计划必须补充态射输入集合和错误集合设计。

## Edge Cases

- BDD 中的名词无法判断是物理真实还是临时状态。
- 一个功能有多个运行时入口，但应共享一个世界 URL。
- 一个输入同时命中多个 input set，需要明确优先级。
- 态射含副作用但没有幂等键。
- 工作流出现环，需要声明终止条件或固定点策略。
- bug 修复引入新的数据分叉，但没有更新态射定义。
- 需求变更只改了 BDD，没有同步 traceability。

## Requirements

### Functional Requirements

- **FR-001**: System MUST represent user-visible requirements as BDD scenarios before implementation planning.
- **FR-002**: System MUST mark unclear business rules with `NEEDS CLARIFICATION`.
- **FR-003**: System MUST prevent implementation details from entering BDD scenario bodies.
- **FR-004**: System MUST assign canonical world URLs to stable physical realities, functions, policies, and events.
- **FR-005**: System MUST detect duplicate or semantically conflicting world URLs before release.
- **FR-006**: System MUST represent backend functions as morphisms with explicit input sets, output sets, mappings, errors, side effects, idempotency, and compensation.
- **FR-007**: System MUST support multiple input sets per morphism for normal, invalid, boundary, legacy, and recovery data.
- **FR-008**: System MUST organize backend behavior as workflows that compose morphisms.
- **FR-009**: System MUST maintain traceability from BDD Scenario to world URL, workflow, morphism, contract, test, and implementation file.
- **FR-010**: System MUST fail quality gates when BDD, world URL, morphism, workflow, or traceability requirements are incomplete.

### Key Entities

- **BddScenario**: User-visible behavior specification with Given/When/Then, risk notes, and clarification markers.
- **WorldUrl**: Canonical identity for physical realities, functions, policies, and events.
- **Morphism**: Functional mapping from input sets to output sets, including strategies and operational boundaries.
- **InputSet**: Named input domain with guard, schema, mapper, priority, and failure behavior.
- **Workflow**: Directed composition of morphism invocations.
- **TraceabilityLink**: Bidirectional relation among BDD, world URL, workflow, morphism, contract, tests, and code.

## Success Criteria

### Measurable Outcomes

- **SC-001**: 100% of P1 user stories have BDD scenarios with Given/When/Then and independent tests.
- **SC-002**: 100% of stable BDD nouns and functions have canonical world URLs or explicit clarification markers.
- **SC-003**: 100% of function world URLs have morphisms with at least normal, invalid, and boundary input sets.
- **SC-004**: 100% of workflow nodes reference a morphism and expose traceability to BDD.
- **SC-005**: A change to any BDD scenario can list impacted world URLs, workflows, morphisms, and contracts in one report.

## Assumptions

- BUF artifacts are text-first and intended for AI coding agents and humans to review.
- The first implementation may use YAML/Markdown contracts before building a full runtime.
- World URL identity is canonical even when projected to HTTP routes or database records.
- Morphism definitions are allowed to be more detailed than BDD because they own implementation risk.
