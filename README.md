# 一、项目结构
```python 
MEC_RATO_Research/
│   ├── phase1_reproduction/          # 第一阶段：算法复现
│   │   ├── src/
│   │   │   ├── models/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── system_model.py       # MEC系统模型定义
│   │   │   │   └── mechanism_model.py    # 机制设计模型
│   │   │   ├── algorithms/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── winner_determination.py  # 赢家确定算法复现
│   │   │   │   └── offloading_decision.py   # 卸载决策算法复现
│   │   │   ├── utils/
│   │   │   │   ├── data_simulator.py       # 数据模拟器
│   │   │   │   └── validation.py          # 复现验证
│   │   │   └── config/
│   │   │       └── reproduction_params.py # 复现参数
│   │   ├── tests/
│   │   │   └── test_reproduction.py       # 复现测试
│   │   └── reproduction_main.py          # 复现主程序
│   ├── phase2_improvement/           # 第二阶段：算法改进
│   │   ├── src/
│   │   │   ├── algorithms/
│   │   │   │   ├── enhanced_offloading.py # 改进的卸载决策
│   │   │   │   ├── simulated_annealing.py # 模拟退火优化
│   │   │   │   └── hybrid_algorithm.py    # 混合算法
│   │   │   ├── optimization/
│   │   │   │   ├── energy_optimizer.py    # 能量优化器
│   │   │   │   └── resource_allocator.py  # 资源分配优化
│   │   │   └── config/
│   │   │       └── improvement_params.py  # 改进参数
│   │   ├── tests/
│   │   │   └── test_improvement.py       # 改进测试
│   │   └── improvement_main.py          # 改进主程序
│   ├── phase3_evaluation/             # 第三阶段：性能评估
│   │   ├── src/
│   │   │   ├── metrics/
│   │   │   │   ├── performance_metrics.py # 性能指标
│   │   │   │   └── statistical_analysis.py # 统计分析
│   │   │   ├── visualization/
│   │   │   │   ├── result_plotter.py     # 结果可视化
│   │   │   │   └── comparison_charts.py  # 对比图表
│   │   │   └── experiments/
│   │   │       ├── baseline_experiment.py # 基线实验
│   │   │       └── improved_experiment.py # 改进实验
│   │   ├── results/                   # 实验结果存储
│   │   │   ├── baseline/
│   │   │   ├── improved/
│   │   │   └── comparisons/
│   │   └── evaluation_main.py         # 评估主程序
│   ├── docs/                         # 文档和论文相关
│   │   ├── paper/
│   │   │   ├── references/           # 参考文献
│   │   │   └── drafts/               # 论文草稿
│   │   ├── presentations/            # 演示材料
│   │   └── project_proposal/         # 项目申请材料
│   ├── data/                         # 数据集
│   │   ├── synthetic/               # 合成数据
│   │   ├── experimental/            # 实验数据
│   │   └── real_world/              # 真实数据（如有）
│   ├── requirements.txt
│   ├── project_plan.md              # 项目计划
│   └── README.md
```