import os
import sys

def create_project_structure(base_path):
    """创建完整的项目结构"""
    
    # 定义项目结构
    structure = {
        'phase1_reproduction': {
            'src': {
                'models': [
                    '__init__.py',
                    'system_model.py',
                    'mechanism_model.py'
                ],
                'algorithms': [
                    '__init__.py',
                    'winner_determination.py',
                    'offloading_decision.py'
                ],
                'utils': [
                    '__init__.py',
                    'data_simulator.py',
                    'validation.py'
                ],
                'config': [
                    '__init__.py',
                    'reproduction_params.py'
                ]
            },
            'tests': [
                'test_reproduction.py'
            ],
            'files': [
                'reproduction_main.py'
            ]
        },
        'phase2_improvement': {
            'src': {
                'algorithms': [
                    '__init__.py',
                    'enhanced_offloading.py',
                    'simulated_annealing.py',
                    'hybrid_algorithm.py'
                ],
                'optimization': [
                    '__init__.py',
                    'energy_optimizer.py',
                    'resource_allocator.py'
                ],
                'config': [
                    '__init__.py',
                    'improvement_params.py'
                ]
            },
            'tests': [
                'test_improvement.py'
            ],
            'files': [
                'improvement_main.py'
            ]
        },
        'phase3_evaluation': {
            'src': {
                'metrics': [
                    '__init__.py',
                    'performance_metrics.py',
                    'statistical_analysis.py'
                ],
                'visualization': [
                    '__init__.py',
                    'result_plotter.py',
                    'comparison_charts.py'
                ],
                'experiments': [
                    '__init__.py',
                    'baseline_experiment.py',
                    'improved_experiment.py'
                ]
            },
            'results': {
                'baseline': [],
                'improved': [],
                'comparisons': []
            },
            'files': [
                'evaluation_main.py'
            ]
        },
        'docs': {
            'paper': {
                'references': [],
                'drafts': []
            },
            'presentations': [],
            'project_proposal': []
        },
        'data': {
            'synthetic': [],
            'experimental': [],
            'real_world': []
        },
        'files': [
            'requirements.txt',
            'project_plan.md',
            'README.md'
        ]
    }

    def create_directories_and_files(path, structure):
        """递归创建目录和文件"""
        for name, content in structure.items():
            current_path = os.path.join(path, name)
            
            if isinstance(content, dict):
                # 创建目录并递归处理
                os.makedirs(current_path, exist_ok=True)
                print(f"创建目录: {current_path}")
                create_directories_and_files(current_path, content)
            elif isinstance(content, list):
                # 创建文件
                for filename in content:
                    filepath = os.path.join(path, filename)
                    with open(filepath, 'w', encoding='utf-8') as f:
                        # 为特定文件添加基本内容
                        if filename.endswith('.py'):
                            if filename == '__init__.py':
                                f.write('"""Package initialization"""\n')
                            else:
                                f.write(f'# {filename}\n')
                                f.write('"""Module documentation"""\n\n')
                                f.write('import numpy as np\n')
                        elif filename == 'README.md':
                            f.write('# MEC RATO Research Project\n\n')
                            f.write('移动边缘计算资源分配与任务卸载研究项目\n')
                        elif filename == 'requirements.txt':
                            f.write('numpy>=1.21.0\n')
                            f.write('scipy>=1.7.0\n')
                            f.write('matplotlib>=3.5.0\n')
                            f.write('pytest>=6.0.0\n')
                    print(f"创建文件: {filepath}")

    # 创建基础目录
    os.makedirs(base_path, exist_ok=True)
    print(f"创建项目根目录: {base_path}")
    
    # 开始创建结构
    create_directories_and_files(base_path, structure)
    
    # 为关键文件添加更详细的内容
    add_detailed_content(base_path)

def add_detailed_content(base_path):
    """为关键文件添加详细内容"""
    
    # system_model.py
    system_model_content = '''"""
MEC系统模型定义
对应论文《Truthful mechanism for joint resource allocation and task offloading in mobile edge computing》中的系统模型
"""

import numpy as np
from dataclasses import dataclass
from typing import List, Dict, Any

@dataclass
class MECSystem:
    """MEC系统模型"""
    N: int = 10  # MD数量
    M: int = 2   # MEC服务器数量
    R: int = 2   # 资源类型数量
    
    def __post_init__(self):
        # 初始化系统参数
        self.bids = None           # b_i - MD投标
        self.demands = None        # d_{i,r} - 资源需求
        self.capacities = None     # c_{m,r} - 服务器容量
        self.frequencies = None    # F_m - CPU频率
        self.coverages = None      # G_m - 覆盖关系
        self.workloads = None      # w_i - 工作负载
        self.runtime_reqs = None   # T_i^{req} - 运行时要求
        self.transmission_times = None  # t_{i,m}^{tra} - 传输时间
        self.computation_freqs = None   # f_{i,m} - 计算频率
        self.local_energy = None   # e_i^l - 本地能耗
        self.remote_energy = None  # e_{i,m}^r - 远程能耗
        self.energy_savings = None # es_{i,m} - 节能
    
    def initialize_from_paper(self, seed=42):
        """按照论文方法初始化系统参数"""
        np.random.seed(seed)
        
        # 投标 (论文中的b_i)
        self.bids = np.random.uniform(10, 100, self.N)
        
        # 资源需求 (论文中的d_{i,r})
        self.demands = np.random.uniform(1, 10, (self.N, self.R))
        
        # 服务器容量 (论文中的c_{m,r})
        self.capacities = np.random.uniform(50, 100, (self.M, self.R))
        
        # CPU频率 (论文中的F_m)
        self.frequencies = np.random.uniform(50, 100, self.M)
        
        # 覆盖关系 (论文中的G_m)
        self.coverages = self._generate_coverage()
        
        # 工作负载 (论文中的w_i)
        self.workloads = np.random.uniform(100, 500, self.N)
        
        # 运行时要求 (论文中的T_i^{req})
        self.runtime_reqs = np.random.uniform(1, 5, self.N)
        
        # 传输时间和计算频率
        self._initialize_timing_data()
        
        # 能耗数据
        self._initialize_energy_data()
    
    def _generate_coverage(self):
        """生成覆盖关系 - 论文中的G_m"""
        coverages = []
        covered_mds = set()
        
        for m in range(self.M):
            available_mds = list(set(range(self.N)) - covered_mds)
            if not available_mds and m == self.M - 1:
                available_mds = list(range(self.N))
            
            size = min(np.random.randint(3, 8), len(available_mds))
            server_cover = np.random.choice(available_mds, size, replace=False).tolist()
            coverages.append(server_cover)
            covered_mds.update(server_cover)
        
        return coverages
    
    def _initialize_timing_data(self):
        """初始化时间和频率数据"""
        self.transmission_times = np.full((self.N, self.M), np.inf)
        self.computation_freqs = np.full((self.N, self.M), np.inf)
        
        for m in range(self.M):
            for i in self.coverages[m]:
                self.transmission_times[i, m] = np.random.uniform(0.1, 1)
                denom = self.runtime_reqs[i] - self.transmission_times[i, m]
                if denom > 1e-6:
                    self.computation_freqs[i, m] = self.workloads[i] / denom
    
    def _initialize_energy_data(self):
        """初始化能耗数据"""
        self.local_energy = np.random.uniform(10, 20, self.N)
        self.remote_energy = np.full((self.N, self.M), np.inf)
        self.energy_savings = np.zeros((self.N, self.M))
        
        for i in range(self.N):
            for m in range(self.M):
                if np.isfinite(self.computation_freqs[i, m]):
                    self.remote_energy[i, m] = np.random.uniform(5, self.local_energy[i] - 1)
                    self.energy_savings[i, m] = self.local_energy[i] - self.remote_energy[i, m]
    
    def validate_system_parameters(self):
        """验证系统参数"""
        validations = []
        
        all_covered = set()
        for coverage in self.coverages:
            all_covered.update(coverage)
        coverage_ok = len(all_covered) == self.N
        validations.append(("Coverage", coverage_ok, f"Covered {len(all_covered)}/{self.N} MDs"))
        
        valid_freqs = np.sum(np.isfinite(self.computation_freqs))
        freq_ok = valid_freqs > 0
        validations.append(("Computation Frequencies", freq_ok, f"Valid frequencies: {valid_freqs}"))
        
        return validations
'''

    # reproduction_main.py
    reproduction_main_content = '''"""
论文算法复现主程序
《Truthful mechanism for joint resource allocation and task offloading in mobile edge computing》
"""

import numpy as np
import time
import sys
import os

# 添加src目录到路径
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from models.system_model import MECSystem
from models.mechanism_model import TruthfulMechanism

def main():
    print("=" * 70)
    print("论文算法复现 - MEC资源分配与任务卸载真实机制")
    print("=" + "=" * 69)
    
    # 1. 初始化MEC系统
    print("\\n1. 初始化MEC系统...")
    system = MECSystem(N=10, M=2, R=2)
    system.initialize_from_paper(seed=42)
    
    # 验证系统参数
    validations = system.validate_system_parameters()
    for name, status, message in validations:
        status_symbol = "✓" if status else "✗"
        print(f"   {status_symbol} {name}: {message}")
    
    # 2. 运行真实机制
    print("\\n2. 运行真实机制...")
    mechanism = TruthfulMechanism(system)
    
    start_time = time.time()
    results = mechanism.run_mechanism()
    end_time = time.time()
    
    # 3. 输出结果
    print("\\n3. 复现结果:")
    print(f"   • 社会福利: {results.social_welfare:.2f}")
    print(f"   • 能量节约: {results.energy_saving:.2f}")
    print(f"   • 赢家数量: {len(results.winners)}")
    print(f"   • 计算时间: {results.computation_time:.4f}秒")
    print(f"   • 分配矩阵形状: {results.allocation.shape}")
    
    # 4. 与论文结果对比
    print("\\n4. 与论文预期结果对比:")
    expected_welfare = 524  # 论文中的基准值
    welfare_diff = results.social_welfare - expected_welfare
    welfare_pct = (welfare_diff / expected_welfare) * 100 if expected_welfare != 0 else 0
    
    print(f"   • 论文社会福利: {expected_welfare}")
    print(f"   • 复现社会福利: {results.social_welfare:.2f}")
    print(f"   • 差异: {welfare_diff:+.2f} ({welfare_pct:+.1f}%)")
    
    expected_energy = 45  # 论文中的基准值
    energy_diff = results.energy_saving - expected_energy
    energy_pct = (energy_diff / expected_energy) * 100 if expected_energy != 0 else 0
    
    print(f"   • 论文能量节约: {expected_energy}")
    print(f"   • 复现能量节约: {results.energy_saving:.2f}")
    print(f"   • 差异: {energy_diff:+.2f} ({energy_pct:+.1f}%)")

if __name__ == "__main__":
    main()
'''

    # mechanism_model.py
    mechanism_model_content = '''"""
机制设计模型实现
对应论文中的真实机制设计
"""

import numpy as np
from dataclasses import dataclass
from typing import Tuple, List
from scipy.optimize import linprog

@dataclass
class MechanismResult:
    """机制设计结果容器"""
    social_welfare: float = 0.0
    energy_saving: float = 0.0
    allocation: np.ndarray = None
    winners: List[int] = None
    computation_time: float = 0.0
    
    def __post_init__(self):
        if self.allocation is None:
            self.allocation = np.array([])
        if self.winners is None:
            self.winners = []

class TruthfulMechanism:
    """真实机制实现 - 对应论文中的机制设计"""
    
    def __init__(self, system):
        self.system = system
        self.results = MechanismResult()
    
    def run_mechanism(self) -> MechanismResult:
        """运行完整的真实机制 - 论文算法1和2"""
        import time
        start_time = time.time()
        
        # 第一阶段：赢家确定 (论文算法1)
        wd_result = self.winner_determination()
        
        # 第二阶段：卸载决策 (论文算法2)  
        od_result = self.offloading_decision(wd_result['winners'])
        
        # 整合结果
        self.results.social_welfare = wd_result['social_welfare']
        self.results.energy_saving = od_result['energy_saving']
        self.results.allocation = od_result['allocation']
        self.results.winners = wd_result['winners']
        self.results.computation_time = time.time() - start_time
        
        return self.results
    
    def winner_determination(self) -> dict:
        """赢家确定算法 - 论文算法1"""
        N, M, R = self.system.N, self.system.M, self.system.R
        x = np.zeros((N, M))
        c_hat = self.system.capacities.copy()
        F_hat = self.system.frequencies.copy()
        
        # 计算Pi值 (论文中的效用函数)
        Pi = self._calculate_pi_values()
        
        # 贪心分配策略
        V = 0
        allocated_mds = set()
        
        # 按Pi值排序所有可能的分配
        allocations = []
        for i in range(N):
            for m in range(M):
                if Pi[i, m] > 0 and i in self.system.coverages[m]:
                    allocations.append((Pi[i, m], i, m))
        
        allocations.sort(reverse=True, key=lambda x: x[0])
        
        # 执行贪心分配
        for pi_val, i, m in allocations:
            if (i not in allocated_mds and 
                self._check_resource_feasibility(i, m, c_hat, F_hat)):
                
                x[i, m] = 1
                allocated_mds.add(i)
                c_hat[m] -= self.system.demands[i]
                F_hat[m] -= self.system.computation_freqs[i, m]
                V += self.system.bids[i]
        
        winners = list(allocated_mds)
        
        return {
            'social_welfare': V,
            'allocation': x,
            'winners': winners,
            'pi_values': Pi
        }
    
    def offloading_decision(self, winners: List[int]) -> dict:
        """卸载决策算法 - 论文算法2 (LP-MESP)"""
        from scipy.optimize import linprog
        
        if not winners:
            return {'energy_saving': 0, 'allocation': np.zeros((self.system.N, self.system.M))}
        
        N, M = self.system.N, self.system.M
        R = self.system.R
        
        # 构建线性规划问题：最大化能量节约
        obj = -self.system.energy_savings.flatten()
        
        # 不等式约束：容量约束
        A_ub, b_ub = self._build_capacity_constraints(N, M, R)
        
        # 等式约束：赢家分配约束
        A_eq, b_eq = self._build_winner_constraints(winners, N, M)
        
        # 边界约束：覆盖关系
        bounds = self._build_coverage_bounds(N, M)
        
        # 求解线性规划
        try:
            res = linprog(obj, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq,
                         bounds=bounds, method='highs')
            
            if res.success:
                x_opt = res.x.reshape(N, M)
                energy_saving = -res.fun
            else:
                # 如果LP失败，使用简单分配
                x_opt, energy_saving = self._fallback_allocation(winners)
        except:
            x_opt, energy_saving = self._fallback_allocation(winners)
        
        return {
            'energy_saving': energy_saving,
            'allocation': x_opt
        }
    
    def _calculate_pi_values(self) -> np.ndarray:
        """计算Pi效用值 - 论文中的公式"""
        N, M, R = self.system.N, self.system.M, self.system.R
        Pi = np.full((N, M), -np.inf)
        
        for i in range(N):
            for m in range(M):
                if (i in self.system.coverages[m] and 
                    np.isfinite(self.system.computation_freqs[i, m])):
                    
                    # 计算资源消耗指标 (论文公式)
                    resource_cost = 0
                    for r in range(R):
                        if self.system.capacities[m, r] > 0:
                            resource_cost += (self.system.demands[i, r] / 
                                            self.system.capacities[m, r])
                    
                    computation_cost = (self.system.computation_freqs[i, m] / 
                                      self.system.frequencies[m])
                    
                    total_cost = resource_cost + computation_cost
                    
                    if total_cost > 1e-6:
                        Pi[i, m] = self.system.bids[i] / np.sqrt(total_cost)
        
        return Pi
    
    def _check_resource_feasibility(self, i: int, m: int, 
                                  c_hat: np.ndarray, F_hat: np.ndarray) -> bool:
        """检查资源可行性"""
        # 检查资源约束
        for r in range(self.system.R):
            if self.system.demands[i, r] > c_hat[m, r]:
                return False
        
        # 检查计算频率约束
        if self.system.computation_freqs[i, m] > F_hat[m]:
            return False
        
        return True
    
    def _build_capacity_constraints(self, N: int, M: int, R: int):
        """构建容量约束"""
        A_ub = []
        b_ub = []
        
        for m in range(M):
            # 资源约束
            for r in range(R):
                row = np.zeros(N * M)
                for i in range(N):
                    row[i * M + m] = self.system.demands[i, r]
                A_ub.append(row)
                b_ub.append(self.system.capacities[m, r])
            
            # CPU频率约束
            row = np.zeros(N * M)
            for i in range(N):
                if np.isfinite(self.system.computation_freqs[i, m]):
                    row[i * M + m] = self.system.computation_freqs[i, m]
                else:
                    row[i * M + m] = 0
            A_ub.append(row)
            b_ub.append(self.system.frequencies[m])
        
        return A_ub, b_ub
    
    def _build_winner_constraints(self, winners: List[int], N: int, M: int):
        """构建赢家约束"""
        A_eq = []
        b_eq = []
        
        for i in winners:
            row = np.zeros(N * M)
            for m in range(M):
                row[i * M + m] = 1
            A_eq.append(row)
            b_eq.append(1)
        
        return A_eq, b_eq
    
    def _build_coverage_bounds(self, N: int, M: int):
        """构建覆盖边界约束"""
        bounds = []
        for i in range(N):
            for m in range(M):
                if (i in self.system.coverages[m] and 
                    np.isfinite(self.system.computation_freqs[i, m])):
                    bounds.append((0, 1))
                else:
                    bounds.append((0, 0))
        return bounds
    
    def _fallback_allocation(self, winners: List[int]):
        """备用分配策略（当LP失败时）"""
        x_fallback = np.zeros((self.system.N, self.system.M))
        energy_saving = 0
        
        for i in winners:
            # 找到能量节约最大的可行服务器
            best_m = -1
            best_saving = -np.inf
            
            for m in range(self.system.M):
                if (i in self.system.coverages[m] and 
                    np.isfinite(self.system.energy_savings[i, m])):
                    
                    if self.system.energy_savings[i, m] > best_saving:
                        best_saving = self.system.energy_savings[i, m]
                        best_m = m
            
            if best_m != -1:
                x_fallback[i, best_m] = 1
                energy_saving += best_saving
        
        return x_fallback, energy_saving
'''

    # simulated_annealing.py
    simulated_annealing_content = '''"""
模拟退火算法实现
用于改进卸载决策，避免局部最优
"""

import numpy as np
import math
import random
from typing import Tuple, List, Dict

class SimulatedAnnealingOptimizer:
    """模拟退火优化器 - 用于改进卸载决策"""
    
    def __init__(self, initial_temp=100, cooling_rate=0.95, max_iterations=1000):
        self.initial_temp = initial_temp
        self.cooling_rate = cooling_rate
        self.max_iterations = max_iterations
        
    def optimize(self, system, initial_allocation, winners) -> Dict:
        """执行模拟退火优化"""
        current_solution = initial_allocation.copy()
        current_energy = self._calculate_energy_saving(current_solution, system.energy_savings)
        best_solution = current_solution.copy()
        best_energy = current_energy
        
        T = self.initial_temp
        
        print(f"开始模拟退火优化: 初始能量节约 = {current_energy:.2f}")
        
        for iteration in range(self.max_iterations):
            # 生成邻域解
            neighbor_solution = self._generate_neighbor(current_solution, winners, system.coverages, system.computation_freqs)
            
            if neighbor_solution is not None:
                neighbor_energy = self._calculate_energy_saving(neighbor_solution, system.energy_savings)
                
                # 计算能量差
                delta_energy = neighbor_energy - current_energy
                
                # 接受准则
                if self._accept_solution(delta_energy, T):
                    current_solution = neighbor_solution
                    current_energy = neighbor_energy
                    
                    # 更新最优解
                    if current_energy > best_energy:
                        best_solution = current_solution.copy()
                        best_energy = current_energy
                        print(f"迭代 {iteration}: 发现更优解, 能量节约 = {best_energy:.2f}")
            
            # 降温
            T *= self.cooling_rate
            
            # 打印进度
            if iteration % 100 == 0:
                print(f"迭代 {iteration}: 温度 = {T:.2f}, 当前能量 = {current_energy:.2f}")
        
        improvement = best_energy - self._calculate_energy_saving(initial_allocation, system.energy_savings)
        print(f"优化完成: 最终能量节约 = {best_energy:.2f}, 改进 = {improvement:.2f}")
        
        return {
            'allocation': best_solution,
            'energy_saving': best_energy,
            'improvement': improvement,
            'iterations': self.max_iterations
        }
    
    def _generate_neighbor(self, current_solution, winners, coverages, computation_freqs):
        """生成邻域解 - 移动一个赢家到其他服务器"""
        if not winners:
            return None
        
        # 随机选择一个赢家
        i = random.choice(winners)
        current_m = np.argmax(current_solution[i, :])
        
        # 寻找可能的替代服务器
        possible_servers = [m for m in range(len(coverages)) 
                          if m != current_m and i in coverages[m] and np.isfinite(computation_freqs[i, m])]
        
        if not possible_servers:
            return None
        
        # 随机选择一个新服务器
        new_m = random.choice(possible_servers)
        
        # 创建新解
        new_solution = current_solution.copy()
        new_solution[i, :] = 0
        new_solution[i, new_m] = 1
        
        return new_solution
    
    def _calculate_energy_saving(self, allocation, energy_savings):
        """计算能量节约"""
        return np.sum(allocation * energy_savings)
    
    def _accept_solution(self, delta_energy, temperature):
        """判断是否接受新解"""
        if delta_energy > 0:
            return True
        elif temperature > 0:
            probability = math.exp(delta_energy / temperature)
            return random.random() < probability
        else:
            return False
'''

    # improvement_main.py
    improvement_main_content = '''"""
算法改进主程序
在复现基础上引入模拟退火优化
"""

import numpy as np
import time
import sys
import os

# 添加路径
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'phase1_reproduction', 'src'))

from models.system_model import MECSystem
from models.mechanism_model import TruthfulMechanism
from algorithms.simulated_annealing import SimulatedAnnealingOptimizer

def main():
    print("=" * 70)
    print("算法改进阶段 - 模拟退火优化")
    print("=" + "=" * 69)
    
    # 1. 使用相同的系统配置确保可比性
    print("\\n1. 初始化MEC系统...")
    system = MECSystem(N=10, M=2, R=2)
    system.initialize_from_paper(seed=42)
    
    # 2. 运行原始机制获取基线
    print("\\n2. 运行原始机制获取基线...")
    mechanism = TruthfulMechanism(system)
    baseline_results = mechanism.run_mechanism()
    
    print(f"   基线结果:")
    print(f"   • 社会福利: {baseline_results.social_welfare:.2f}")
    print(f"   • 能量节约: {baseline_results.energy_saving:.2f}")
    
    # 3. 应用模拟退火优化
    print("\\n3. 应用模拟退火优化...")
    sa_optimizer = SimulatedAnnealingOptimizer(
        initial_temp=100,
        cooling_rate=0.95,
        max_iterations=1000
    )
    
    start_time = time.time()
    improved_results = sa_optimizer.optimize(
        system,
        baseline_results.allocation,
        baseline_results.winners
    )
    end_time = time.time()
    
    # 4. 输出改进结果
    print("\\n4. 改进结果:")
    print(f"   • 优化后能量节约: {improved_results['energy_saving']:.2f}")
    print(f"   • 改进量: {improved_results['improvement']:.2f}")
    print(f"   • 改进百分比: {(improved_results['improvement'] / baseline_results.energy_saving * 100):.1f}%")
    print(f"   • 优化时间: {end_time - start_time:.2f}秒")
    print(f"   • 迭代次数: {improved_results['iterations']}")
    
    # 5. 性能对比
    print("\\n5. 性能对比:")
    print(f"   {'指标':<15} {'原始算法':<12} {'改进算法':<12} {'改进量':<10}")
    print(f"   {'-'*15} {'-'*12} {'-'*12} {'-'*10}")
    print(f"   {'能量节约':<15} {baseline_results.energy_saving:<12.2f} {improved_results['energy_saving']:<12.2f} {improved_results['improvement']:<10.2f}")
    print(f"   {'社会福利':<15} {baseline_results.social_welfare:<12.2f} {baseline_results.social_welfare:<12.2f} {'N/A':<10}")

if __name__ == "__main__":
    main()
'''

    # 写入关键文件
    key_files = {
        'phase1_reproduction/src/models/system_model.py': system_model_content,
        'phase1_reproduction/src/models/mechanism_model.py': mechanism_model_content,
        'phase1_reproduction/reproduction_main.py': reproduction_main_content,
        'phase2_improvement/src/algorithms/simulated_annealing.py': simulated_annealing_content,
        'phase2_improvement/improvement_main.py': improvement_main_content
    }
    
    for file_path, content in key_files.items():
        full_path = os.path.join(base_path, file_path)
        with open(full_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"写入详细内容: {full_path}")

def main():
    """主函数"""
    base_path = r"E:\临时\研究计划"
    
    print("开始创建MEC RATO研究项目结构...")
    print(f"项目根目录: {base_path}")
    print("-" * 50)
    
    try:
        create_project_structure(base_path)
        print("-" * 50)
        print("项目结构创建完成！")
        print("\n下一步:")
        print("1. 运行 phase1_reproduction/reproduction_main.py 进行算法复现")
        print("2. 运行 phase2_improvement/improvement_main.py 进行算法改进")
        print("3. 安装依赖: pip install -r requirements.txt")
        
    except Exception as e:
        print(f"创建项目结构时出错: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())