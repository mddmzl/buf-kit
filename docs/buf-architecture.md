# BUF Framework Architecture

## 1. 定位

BUF 是一个面向 vibe coding 的规格化框架。它不把自然语言需求直接推给代码生成器，而是先把需求收束为三类可检查对象：

- **BDD**：描述用户可观察的交互接口，限定用户需求、验收条件和业务风险。
- **世界 URL**：标定唯一的物理真实、逻辑资源和功能入口，避免同一事物被多个名字重复描述。
- **态射**：标定实际功能映射，用输入集合、输出集合、映射策略、错误策略和副作用边界组织后端能力。

BUF 的目标不是用范畴论包装工程，而是给 AI 编程过程提供清晰边界：用户说什么、世界中有什么、系统如何把输入映射成输出，三者分别落在不同的 artifact 中。

## 2. 核心术语

| 术语 | BUF 定义 | 不应承担的职责 |
| --- | --- | --- |
| BDD | 用户可观察行为的规格。用 Given/When/Then 描述前置状态、用户动作和可验证结果。 | 不描述数据库表、类结构、内部算法和异常分支实现细节。 |
| 用户交互接口 | 用户能看到、输入、触发和验证的行为面。可以是 UI、CLI、API consumer flow 或对话流程。 | 不等同于前端页面，也不等同于后端接口。 |
| 需求风险 | 业务含义不清、验收口径不清、用户路径缺失、权限边界不清等来自“想要什么”的风险。 | 不包含数据脏值、实现 bug、网络失败、迁移兼容等实现层风险。 |
| 世界 URL | 对唯一物理真实、逻辑资源、功能入口或政策规则的稳定标识。它是身份，不只是路由。 | 不承载临时查询条件，不表达一次性执行上下文。 |
| 物理真实 | 系统外或系统内被长期追踪的真实对象，例如用户、订单、设备、文件、账户、审批实例。 | 不等同于某次请求中的 DTO 或页面状态。 |
| 功能 | 可以被调用、组合、审计和版本化的能力，例如“计算价格”“提交审批”“生成摘要”。 | 不等同于单个函数名；函数只是功能的一种实现载体。 |
| 态射 | 从一个或多个输入集合到输出集合的可执行映射。形式为 `m: I -> O`，并带有前置条件、策略、错误处理、副作用和可观测性。 | 不描述用户想做什么；它描述系统如何处理已定义输入。 |
| 输入集合 | 态射可接受的一组输入域。一个通用态射可以声明多个输入集合，例如正常输入、缺省输入、脏数据输入、遗留输入和对抗输入。 | 不用一个“万能 any”掩盖数据差异。 |
| 工作流 | 态射的有向组合。工作流把多个态射按顺序、分支、并行、补偿关系组织为可执行后端功能路径。 | 不替代 BDD；工作流是实现组织方式，不是用户需求文本。 |
| 同构 | BDD 场景图、工作流图、世界 URL 图、态射图之间的结构可追溯关系。 | 不要求所有图完全长得一样，只要求关键节点和边能双向解释。 |

## 3. 三层责任边界

BUF 将规格拆成三个层面，每个层面只承担自己能被验证的责任。

### 3.1 BDD 层：锁定用户需求风险

BDD 是需求风险的边界。任何来自用户意图、业务规则和验收标准的不确定性，必须在 BDD 中暴露，而不是推迟到后端实现中猜测。

BDD 必须回答：

- 用户是谁，处于什么业务前置状态。
- 用户触发了什么可观察动作。
- 用户和业务方如何判断这次行为成功。
- 权限、失败提示、可撤销性、审计可见性等用户可感知规则是什么。
- 哪些需求还不清楚，需要标记为 `NEEDS CLARIFICATION`。

BDD 不应回答：

- 用哪张表存。
- 调哪个类。
- 用哪个重试算法。
- 如何适配脏数据。
- 后端内部如何拆服务。

### 3.2 世界 URL 层：锁定唯一真实和功能身份

世界 URL 是 identity contract。它给物理真实和功能入口命名，使 BDD、工作流和态射能引用同一个对象。

推荐格式：

```text
buf://world/{domain}/{kind}/{stable-id}
```

字段说明：

| 字段 | 示例 | 说明 |
| --- | --- | --- |
| `domain` | `commerce`, `identity`, `workflow` | 业务域或系统域。 |
| `kind` | `physical`, `data`, `function`, `policy`, `event` | 被标识对象的世界类型。 |
| `stable-id` | `order/ORD-001`, `submit-approval` | 稳定身份，不随实现位置变化。 |

运行时 HTTP URL 可以作为世界 URL 的一个投影，例如：

```text
buf://world/commerce/function/submit-approval
https://api.example.com/commerce/approvals/{approval-id}/submit
```

二者职责不同：世界 URL 标识“这是什么”，HTTP URL 标识“这次怎么访问”。

### 3.3 态射层：锁定实现映射、数据多样性和 bug 风险

态射是后端能力的最小可治理单元。每个态射必须显式声明：

- 源世界 URL 和目标世界 URL。
- 输入集合和输出集合。
- 每个输入集合对应的映射策略。
- 数据校验、归一化、分叉处理和 fallback。
- 副作用、幂等键、事务边界和补偿态射。
- 可观测字段：trace id、span name、业务事件、错误码。

通用可扩展态射不靠隐藏条件分支实现，而靠多个输入集合和策略表实现。

示例：

```yaml
morphism: submit-approval
world_url: buf://world/workflow/function/submit-approval
signature: submitApproval: ApprovalInputSet -> ApprovalResult
input_sets:
  normal:
    guard: approval_id exists and actor has approver role
    mapper: mapNormalApproval
  missing_comment:
    guard: comment is empty and policy allows empty comment
    mapper: mapApprovalWithDefaultComment
  legacy_status:
    guard: status in ["PENDING_REVIEW", "WAITING_APPROVAL"]
    mapper: normalizeLegacyStatusThenSubmit
  invalid_actor:
    guard: actor lacks permission
    mapper: rejectWithPermissionError
outputs:
  approved: ApprovalResult.approved
  rejected: ApprovalResult.rejected
  failed: ApprovalResult.failed
effects:
  - update approval status
  - append audit event
  - publish workflow.state_changed
compensation: revert-approval-status
```

这类定义把数据多样性、个别分叉和 bug 风险都限制在态射内部，避免它们泄漏到 BDD 或散落在多处业务代码中。

## 4. 端到端建模流程

### 4.1 从用户语句到 BDD

用户自然语言先被改写为 BDD，不直接进入实现。

```gherkin
Feature: 审批提交
  Scenario: 有权限的审批人提交审批
    Given 审批实例 "A-1001" 处于 "待审批" 状态
    And 用户 "U-2001" 是该实例的审批人
    When 用户提交审批意见 "同意"
    Then 审批实例状态变为 "已通过"
    And 页面显示 "审批成功"
```

这里的风险是需求风险：状态名称是否准确、审批人规则是否准确、成功提示是否符合产品预期。

### 4.2 从 BDD 到世界 URL

BDD 中出现的稳定对象和能力必须绑定世界 URL：

| BDD 元素 | 世界 URL |
| --- | --- |
| 审批实例 `A-1001` | `buf://world/workflow/physical/approval/A-1001` |
| 用户 `U-2001` | `buf://world/identity/physical/user/U-2001` |
| 提交审批 | `buf://world/workflow/function/submit-approval` |
| 审批政策 | `buf://world/workflow/policy/approval-submit-policy` |

如果一个 BDD 名词无法绑定世界 URL，说明该名词还不是稳定对象，需要继续澄清。

### 4.3 从世界 URL 到工作流

后端功能不直接按接口散落组织，而是按工作流组织态射组合：

```text
validateActor -> loadApproval -> normalizeInput -> applyPolicy -> persistStatus -> emitAuditEvent
```

工作流节点是态射调用，边是数据依赖、控制分支或补偿关系。工作流承接 BDD 的 When，但它不复述 BDD；它把用户动作拆成可执行后端路径。

### 4.4 从工作流到态射

每个工作流节点必须落到态射定义：

| 工作流节点 | 态射职责 | 风险边界 |
| --- | --- | --- |
| `validateActor` | 判断用户是否可执行该功能 | 权限数据缺失、角色继承、越权请求 |
| `loadApproval` | 装载审批实例 | 不存在、已删除、版本冲突 |
| `normalizeInput` | 归一化输入 | 空评论、旧状态枚举、非法字符 |
| `applyPolicy` | 执行审批政策 | 政策分叉、灰度策略、异常政策 |
| `persistStatus` | 写入状态 | 幂等、事务、并发冲突 |
| `emitAuditEvent` | 发布审计事件 | 消息失败、重复事件、补偿 |

## 5. BUF 质量门禁

### 5.1 BDD Boundary Gate

- 每个用户故事至少有一个 Given/When/Then 验收场景。
- 所有用户可见风险都在 BDD 中表达。
- 不清楚的业务规则标记为 `NEEDS CLARIFICATION`。
- BDD 中不得出现内部类名、表名、队列名、算法名。

### 5.2 World URL Identity Gate

- BDD 中的稳定名词必须绑定世界 URL。
- 每个世界 URL 有唯一 owner、domain、kind 和版本策略。
- 同一物理真实不得拥有多个 canonical 世界 URL。
- 运行时 URL 变更不得改变世界 URL 身份。

### 5.3 Morphism Coverage Gate

- 每个功能世界 URL 至少有一个态射实现。
- 每个态射声明输入集合、输出集合、错误集合和副作用。
- 数据分叉必须落在输入集合和 mapper 中。
- 已知 bug、脏数据、遗留格式必须成为显式输入集合或错误集合。

### 5.4 Workflow Composition Gate

- 后端能力必须由态射工作流组织。
- 工作流的每条边说明是顺序、分支、并行还是补偿。
- 有副作用的态射必须有幂等键和补偿策略。
- 工作流必须能反向追溯到 BDD Scenario 和世界 URL。

## 6. 与 spec-kit 的关系

BUF 可以作为 spec-kit 的项目宪法和领域化模板使用：

- `constitution.md`：写 BUF 的不可破坏原则，例如 BDD 只管用户需求，世界 URL 只管身份，态射只管映射。
- `spec.md`：写用户故事、BDD 场景、需求风险和成功指标。
- `plan.md`：写技术路线、世界 URL 注册方式、态射元模型、工作流运行时和质量门禁。
- `data-model.md`：写 BDD、WorldUrl、Morphism、InputSet、Workflow 等核心实体。
- `contracts/`：写世界 URL 和态射描述的机器契约。
- `tasks.md`：按用户故事拆任务，先建规格、契约和测试，再实现运行时。

spec-kit 的价值在于把 AI 从“直接写代码”拉回“先产出可执行规格”。BUF 在这个基础上增加了三条更硬的边界：需求风险只在 BDD，身份唯一性只在世界 URL，数据和实现风险只在态射。

## 7. 设计洞察

1. **BDD 不是测试文件，而是风险容器**：用户需求越模糊，越应该显式进入 BDD，而不是让实现层吸收歧义。
2. **世界 URL 是语义主键**：数据库主键、HTTP 路径和函数名都会变，世界 URL 应尽量不变。
3. **态射是 bug 的隔离舱**：脏数据、个别分叉、遗留兼容和错误恢复都应被建模为输入集合、映射策略和补偿策略。
4. **工作流是后端组织单位**：后端不是 endpoint 堆叠，而是可组合态射图。endpoint 只是工作流入口的一种投影。
5. **通用性来自显式扩展点，不来自模糊抽象**：一个可扩展态射必须列出输入集合和策略表，而不是用 `any -> any` 逃避建模。
6. **同构是追溯关系，不是形式主义**：只要 BDD、URL、工作流、态射之间能双向解释变更影响，就达到了工程上有价值的同构。

## 8. 最小可行落地

MVP 只需要五个 artifact：

1. `features/*.feature`：BDD 场景。
2. `world-urls.yaml`：世界 URL 注册表。
3. `morphisms/*.yaml`：态射定义。
4. `workflows/*.yaml`：态射组合图。
5. `traceability.yaml`：BDD、世界 URL、工作流和态射之间的追溯索引。

MVP 验收标准：

- 一个用户场景能从 BDD 追溯到世界 URL。
- 一个功能世界 URL 能追溯到工作流入口。
- 一个工作流能展开为多个态射。
- 每个态射至少覆盖正常输入、非法输入和一个已知边界输入。
- 任意变更能指出影响的 BDD、URL、工作流和态射集合。
