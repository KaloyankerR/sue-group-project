# SUE LangChain Multi-Agent Architecture

## System Overview Diagram

```mermaid
graph TB
    %% Input Layer
    CodeFile[📄 Python Code File] --> System{🚀 SUE LangChain System}
    
    %% Tools Layer
    System --> ToolsLayer[🛠️ Tools Layer]
    ToolsLayer --> MetricsTool[📊 CodeMetricsTool<br/>AST Analysis]
    ToolsLayer --> PolicyTool[📋 PolicyCheckerTool<br/>Rule Validation]
    
    %% Tool Outputs
    MetricsTool --> Metrics[📈 Code Metrics<br/>• Lines: 138<br/>• Functions: 12<br/>• Complexity: 18]
    PolicyTool --> Violations[⚠️ Policy Violations<br/>• File size checks<br/>• Function length<br/>• Team standards]
    
    %% Agent Layer
    Metrics --> AgentLayer[🤖 Agent Layer]
    Violations --> AgentLayer
    CodeFile --> AgentLayer
    
    AgentLayer --> CodeReviewer[👨‍💻 Code Review Agent<br/>Quality & Best Practices]
    AgentLayer --> SecurityAgent[🔒 Security Agent<br/>Vulnerability Detection]
    
    %% Agent Processing
    CodeReviewer --> CodeAnalysis[🔍 Code Analysis<br/>• Complexity issues<br/>• Style violations<br/>• Best practices]
    SecurityAgent --> SecurityAnalysis[🛡️ Security Analysis<br/>• Hardcoded secrets<br/>• SQL injection<br/>• API key exposure]
    
    %% Structured Output
    CodeAnalysis --> PydanticModels[📋 Pydantic Models]
    SecurityAnalysis --> PydanticModels
    
    PydanticModels --> AgentAnalysisModel[🏗️ AgentAnalysis<br/>• agent_name<br/>• score<br/>• issues<br/>• confidence]
    PydanticModels --> CodeIssueModel[🐛 CodeIssue<br/>• type<br/>• severity<br/>• message<br/>• suggestion]
    
    %% Coordination Layer
    AgentAnalysisModel --> Coordination[🧠 Coordination Layer]
    CodeIssueModel --> Coordination
    
    Coordination --> ResultSynthesis[⚙️ Result Synthesis<br/>• Weighted scoring<br/>• Issue aggregation<br/>• Confidence calculation]
    Coordination --> Memory[💾 Memory Management<br/>• Analysis history<br/>• Context tracking]
    
    %% Final Output
    ResultSynthesis --> FinalResult[📊 Final Analysis Result<br/>• Overall Score: 6.4/10<br/>• Combined Issues<br/>• Recommendations]
    
    %% Styling
    classDef toolClass fill:#e1f5fe,stroke:#01579b,stroke-width:2px
    classDef agentClass fill:#f3e5f5,stroke:#4a148c,stroke-width:2px
    classDef dataClass fill:#e8f5e8,stroke:#1b5e20,stroke-width:2px
    classDef coordinationClass fill:#fff3e0,stroke:#e65100,stroke-width:2px
    
    class MetricsTool,PolicyTool toolClass
    class CodeReviewer,SecurityAgent agentClass
    class Metrics,Violations,CodeAnalysis,SecurityAnalysis,PydanticModels,AgentAnalysisModel,CodeIssueModel dataClass
    class Coordination,ResultSynthesis,Memory,FinalResult coordinationClass
```

## Detailed Agent Workflow

```mermaid
sequenceDiagram
    participant User
    participant System as 🚀 SUE System
    participant MT as 📊 MetricsTool
    participant PT as 📋 PolicyTool
    participant CR as 👨‍💻 CodeReviewer
    participant SA as 🔒 SecurityAgent
    participant Coord as 🧠 Coordinator
    participant Mem as 💾 Memory
    
    User->>System: analyze_file("complex_api_service.py")
    
    Note over System: 🔍 LangChain Multi-Agent Analysis
    
    System->>MT: run(code)
    MT-->>System: CodeMetrics (lines, functions, complexity)
    
    System->>PT: run(metrics)
    PT-->>System: Policy violations list
    
    par Agent Analysis
        System->>CR: analyze(code, metrics, violations)
        CR-->>System: AgentAnalysis (score: 8/10, issues: 1)
    and
        System->>SA: analyze(code)
        SA-->>System: AgentAnalysis (score: 4/10, issues: 2)
    end
    
    System->>Coord: coordinate_agents(results)
    Coord->>Coord: Calculate weighted scores
    Coord->>Coord: Aggregate issues
    Coord->>Coord: Synthesize recommendations
    Coord-->>System: Final coordinated result
    
    System->>Mem: save_context(analysis)
    Mem-->>System: Context saved
    
    System-->>User: 📊 Complete Analysis Result
    
    Note over User,Mem: 🎯 Overall Score: 6.4/10<br/>✅ LangChain Patterns Demonstrated
```

## LangChain Component Architecture

```mermaid
classDiagram
    class LangChainStyleAnalyzer {
        +CodeMetricsTool metrics_tool
        +PolicyCheckerTool policy_tool
        +CodeReviewAgent code_reviewer
        +SecurityAgent security_agent
        +List memory
        +analyze_file(file_path) Dict
        +coordinate_agents() Dict
        +print_results(result) void
    }
    
    class CodeMetricsTool {
        +str name
        +str description
        +run(code) Dict
        -_parse_ast(code) AST
    }
    
    class PolicyCheckerTool {
        +str name
        +str description
        +Dict policies
        +run(metrics) List[str]
        -_load_policies() Dict
    }
    
    class CodeReviewAgent {
        +str name
        +List tools
        +List memory
        +analyze(code, metrics, violations) AgentAnalysis
    }
    
    class SecurityAgent {
        +str name
        +List tools
        +List memory
        +analyze(code) AgentAnalysis
    }
    
    class AgentAnalysis {
        +str agent_name
        +int score
        +str summary
        +List[CodeIssue] issues
        +float confidence
    }
    
    class CodeIssue {
        +str type
        +str severity
        +str message
        +int line_number
        +str suggestion
    }
    
    class CodeMetrics {
        +int total_lines
        +int function_count
        +int class_count
        +int complexity_score
        +int max_function_length
    }
    
    LangChainStyleAnalyzer --> CodeMetricsTool
    LangChainStyleAnalyzer --> PolicyCheckerTool
    LangChainStyleAnalyzer --> CodeReviewAgent
    LangChainStyleAnalyzer --> SecurityAgent
    
    CodeReviewAgent --> AgentAnalysis
    SecurityAgent --> AgentAnalysis
    AgentAnalysis --> CodeIssue
    
    CodeMetricsTool --> CodeMetrics
    
    %% Pydantic Models
    class AgentAnalysis {
        <<Pydantic Model>>
    }
    class CodeIssue {
        <<Pydantic Model>>
    }
    class CodeMetrics {
        <<Pydantic Model>>
    }
```

## Data Flow & Processing Pipeline

```mermaid
flowchart LR
    subgraph Input ["📥 Input"]
        A[Python Code File]
    end
    
    subgraph Tools ["🛠️ LangChain Tools"]
        B[CodeMetricsTool]
        C[PolicyCheckerTool]
    end
    
    subgraph Processing ["⚙️ Processing"]
        D[AST Parsing]
        E[Policy Validation]
        F[Metrics Extraction]
    end
    
    subgraph Agents ["🤖 LangChain Agents"]
        G[Code Review Agent]
        H[Security Agent]
    end
    
    subgraph Models ["📋 Pydantic Models"]
        I[AgentAnalysis]
        J[CodeIssue]
    end
    
    subgraph Coordination ["🧠 Coordination"]
        K[Result Synthesis]
        L[Memory Management]
        M[Score Calculation]
    end
    
    subgraph Output ["📤 Output"]
        N[Final Analysis Report]
    end
    
    A --> B
    A --> C
    B --> D
    B --> F
    C --> E
    
    D --> G
    E --> G
    F --> G
    A --> H
    
    G --> I
    H --> I
    I --> J
    
    I --> K
    J --> K
    K --> L
    K --> M
    
    L --> N
    M --> N
    
    %% Styling
    classDef inputClass fill:#e3f2fd,stroke:#1976d2
    classDef toolClass fill:#e8f5e8,stroke:#388e3c
    classDef agentClass fill:#fce4ec,stroke:#c2185b
    classDef modelClass fill:#fff3e0,stroke:#f57c00
    classDef coordClass fill:#f3e5f5,stroke:#7b1fa2
    classDef outputClass fill:#e0f2f1,stroke:#00695c
    
    class A inputClass
    class B,C toolClass
    class G,H agentClass
    class I,J modelClass
    class K,L,M coordClass
    class N outputClass
```

## Key LangChain Benefits Demonstrated

```mermaid
mindmap
  root)🔗 LangChain Benefits(
    🛠️ Tool-Based Architecture
      Reusable Components
      Clear Separation
      Easy Testing
      Composable Design
    
    🤖 Agent Specialization
      Code Review Focus
      Security Focus
      Domain Expertise
      Parallel Processing
    
    📋 Structured Output
      Pydantic Models
      Type Safety
      Reliable Parsing
      Data Validation
    
    🧠 Coordination
      Multi-Agent Results
      Weighted Scoring
      Intelligent Synthesis
      Context Management
    
    💾 Memory Management
      Analysis History
      Context Tracking
      Session Persistence
      Learning Capability
    
    🎯 Scalability
      Easy Extension
      New Agent Addition
      Tool Integration
      Workflow Expansion
```
