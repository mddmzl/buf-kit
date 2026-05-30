# Feature Specification: Node/Python BUF Runtime Standard

**Feature Branch**: `002-node-python-runtime`  
**Created**: 2026-05-30  
**Status**: Draft  
**Input**: User description: "Node.js 作为用户前端语言，Python 作为后端。把规范都写好，选择一个可落地的规范，可以把 nodejs/python 规范到小范式而不是所有语言生态特性，但要做到可追溯、隔离故障和测试。"

## User Scenarios & Testing

### User Story 1 - 前端只承载用户交互壳 (Priority: P1)

前端开发者使用 Node.js/TypeScript 实现用户交互时，必须把 UI 状态、用户事件、BDD 场景和后端调用连接起来，但不能承载业务真相和态射分支。

**Why this priority**: BUF 的需求风险在 BDD，数据和业务分叉在态射。如果前端承载业务真相，追溯链会断裂。

**Independent Test**: 检查 TypeScript 前端是否只有状态机、事件分发、API envelope 和渲染逻辑，没有业务策略、数据修复和未追踪副作用。

**Acceptance Scenarios**:

1. **Given** 用户点击"提交审批"，**When** 前端处理该动作，**Then** 前端生成包含 `trace_id`、`scenario_id` 和 `world_url` 的 `BufEvent`。
2. **Given** 后端返回 `MORPHISM_INPUT_INVALID`，**When** 前端接收错误 envelope，**Then** 前端显示用户安全错误信息并保留 trace id。
3. **Given** 前端组件需要判断审批人权限，**When** 该判断影响业务真相，**Then** 组件不得自行判断，必须调用后端态射。

---

### User Story 2 - 后端以 Python 态射内核执行功能 (Priority: P1)

后端开发者使用 Python 实现功能时，必须把每个功能定义为态射，把数据分叉放进 input set，把执行顺序交给 workflow。

**Why this priority**: 这是隔离故障和 bug 风险的核心。

**Independent Test**: 检查每个 Python morphism 模块是否有 `match_input_set`、mapper、`execute`、typed `BufResult`、输入集合测试和错误追踪字段。

**Acceptance Scenarios**:

1. **Given** 输入是正常审批提交，**When** Python 后端执行 `submit-approval`，**Then** `normal` input set 被命中并返回成功 `BufResult`。
2. **Given** 输入用户无审批权限，**When** Python 后端执行该态射，**Then** `invalid_actor` input set 返回 `BufError`，且不执行状态写入 effect。
3. **Given** 审批状态使用遗留枚举，**When** Python 后端执行该态射，**Then** `legacy_status` input set 负责归一化，而不是让前端或 BDD 处理。

---

### User Story 3 - 跨语言契约统一 (Priority: P1)

前后端必须通过统一 BUF envelope 通信，使 Node 和 Python 共享 trace、scenario、world URL、错误和追溯信息。

**Why this priority**: 没有统一契约，测试和故障隔离无法跨语言闭环。

**Independent Test**: 使用同一组请求/响应例子验证 TypeScript 类型和 Python Pydantic 模型都能解析，并拒绝缺少 trace 字段的 envelope。

**Acceptance Scenarios**:

1. **Given** Node 前端发送请求 envelope，**When** Python API 接收请求，**Then** API 边界校验 `trace_id`、`scenario_id`、`world_url` 和 `event`。
2. **Given** Python 后端返回错误，**When** Node API client 解析响应，**Then** 错误保留 `layer`、`fault_owner`、`workflow_ref`、`morphism_ref` 和 `input_set`。
3. **Given** 响应缺少 `trace_id`，**When** 前端 contract test 运行，**Then** 测试失败。

---

### User Story 4 - 故障隔离到具体层和输入集合 (Priority: P1)

维护者排查错误时，必须能从响应和日志定位故障属于 BDD、前端、API、workflow、morphism、effect 或 world URL，并进一步定位到 morphism input set。

**Why this priority**: BUF 的价值在于把失败从"功能坏了"缩小到"哪个层、哪个态射、哪个输入集合坏了"。

**Independent Test**: 触发典型错误，检查 envelope、日志和测试报告是否包含 layer、fault_owner、workflow_ref、morphism_ref、input_set 和 trace_id。

**Acceptance Scenarios**:

1. **Given** world URL 未注册，**When** API 收到请求，**Then** 系统在 workflow 执行前返回 `WORLD_URL_UNKNOWN`。
2. **Given** workflow 中 `persistStatus` 成功但 `emitAuditEvent` 失败，**When** workflow 处理失败，**Then** 错误标记为 `effect` 层并触发补偿策略。
3. **Given** input set guard 互相重叠，**When** morphism 测试运行，**Then** 必须通过 priority 测试证明匹配确定性。

---

### User Story 5 - 测试覆盖可追溯链 (Priority: P2)

测试负责人需要一套最小测试标准，覆盖 BDD、契约、前端交互、态射 input set、workflow、API integration 和 E2E smoke。

**Why this priority**: 没有测试矩阵，规范会停留在文档层。

**Independent Test**: 检查每个 P1 scenario 是否有 traceability link 指向前端测试、后端态射测试、workflow 测试和源文件。

**Acceptance Scenarios**:

1. **Given** 一个 P1 BDD scenario，**When** CI 检查 traceability，**Then** 找不到测试链路时失败。
2. **Given** 一个 morphism 新增 bug-derived input set，**When** CI 运行，**Then** 没有对应 morphism test 时失败。
3. **Given** 前后端 contract example 不一致，**When** contract test 运行，**Then** Node 和 Python 测试都失败。

## Edge Cases

- 前端需要缓存草稿，但草稿不是业务真相。
- 用户重复点击提交，必须依赖 idempotency key。
- 后端 workflow 已执行部分 effect 后失败。
- 后端抛出框架异常但没有 BUF envelope。
- input set guard 重叠导致不确定匹配。
- 前端 contract 类型和 Python Pydantic 模型漂移。
- world URL 指向 retired function。

## Requirements

### Functional Requirements

- **FR-001**: Runtime MUST use Node.js 24 LTS with TypeScript for frontend interaction shell.
- **FR-002**: Runtime MUST use Python 3.13 for backend morphism/workflow execution.
- **FR-003**: Frontend MUST represent user flows as explicit discriminated-union state machines.
- **FR-004**: Frontend MUST send all backend calls through a single API client that preserves BUF envelope fields.
- **FR-005**: Backend MUST expose function execution through a world URL based route.
- **FR-006**: Backend morphisms MUST return typed `BufResult` or `BufError`.
- **FR-007**: Backend workflow MUST compose morphisms and own sequence, branch, parallel, and compensation semantics.
- **FR-008**: Every error MUST include traceability fields sufficient for fault isolation.
- **FR-009**: Every P1 scenario MUST have traceability from BDD to frontend event, world URL, API route, workflow, morphism, input set, tests, and source files.
- **FR-010**: CI MUST fail when morphism input-set tests, contract tests, workflow tests, or traceability links are missing.

### Key Entities

- **BufEnvelope**: Cross-language request/response carrier.
- **BufEvent**: Frontend user action mapped from BDD.
- **BufError**: Typed fault object with layer ownership and traceability.
- **FrontendState**: Discriminated union state for a user flow.
- **PythonMorphism**: Python module implementing input-set matching and mapping.
- **PythonWorkflow**: Ordered composition of morphisms and failure policy.
- **RuntimeTraceabilityLink**: Link from BDD to frontend/backend tests and source.

## Success Criteria

### Measurable Outcomes

- **SC-001**: 100% of frontend backend calls include `trace_id`, `scenario_id`, and `world_url`.
- **SC-002**: 100% of Python morphisms have normal, invalid, and boundary input-set tests.
- **SC-003**: 100% of errors returned to frontend include `layer`, `fault_owner`, and trace references.
- **SC-004**: 100% of P1 scenarios have at least one frontend interaction test, one backend morphism test, and one workflow test.
- **SC-005**: Contract examples parse successfully in both TypeScript and Python test suites.

## Assumptions

- Node.js means Node-managed TypeScript frontend tooling and runtime adapters, not backend business logic.
- Python backend may expose HTTP through FastAPI but business logic remains framework-independent inside morphisms and workflows.
- Runtime version pins can be revised only through a new spec or amended constitution.
