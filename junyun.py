import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

import os
if not os.path.exists('uniform_distribution_results'):
    os.makedirs('uniform_distribution_results')

# 定义区间和对应的颜色
intervals = [(0, 1), (0, 5), (0, 10), (10, 20)]
hist_colors = ['cyan', 'yellow', 'darkorange', 'magenta']  # 直方图的颜色
fit_colors = ['darkcyan', 'goldenrod', 'firebrick', 'darkviolet']  # 拟合曲线的颜色

# 生成均匀分布的随机数
def generate_uniform_random_numbers(a, b, size=1000):
    return np.random.uniform(a, b, size)

# 绘制直方图及拟合线
def plot_histogram_with_fit(data, a, b, hist_color, fit_color):
    # 绘制直方图
    plt.hist(data, bins=30, edgecolor='black', alpha=0.7, color=hist_color, density=True)
    
    # 拟合线（均匀分布的PDF）
    x = np.linspace(a, b, 1000)
    pdf = np.ones_like(x) / (b - a)
    plt.plot(x, pdf, color=fit_color, lw=2, label=f'Fit [{a},{b}]')

    plt.title(f"Uniform Distribution in [{a}, {b}] with Fit Line")
    plt.xlabel("Value")
    plt.ylabel("Density")
    plt.grid(True)

# 绘制直方图及正态分布拟合曲线
def plot_histogram_with_normal_fit(data, hist_color, fit_color,a ,b):
    # 绘制直方图
    plt.hist(data, bins=30, edgecolor='black', alpha=0.7, color=hist_color, density=True)
    
    mean, std = np.mean(data), np.std(data)
    
    # 绘制正态分布的拟合曲线
    x = np.linspace(min(data), max(data), 1000)
    pdf = norm.pdf(x, mean, std)
    plt.plot(x, pdf, color=fit_color, lw=2, label=f'Normal Fit ($\mu={mean:.2f}$, $\sigma={std:.2f}$)')

    plt.title(f"U under interval [{a}, {b}] with Normal Fit Line")
    plt.xlabel("U")
    plt.ylabel("Density")
    plt.grid(True)

def task_1(intervals, hist_colors, fit_colors):
    plt.figure(figsize=(12, 10))

    for i, (a, b) in enumerate(intervals):
        data = generate_uniform_random_numbers(a, b)
        plt.subplot(2, 2, i + 1)
        plot_histogram_with_fit(data, a, b, hist_colors[i], fit_colors[i])

    plt.tight_layout()
    plt.savefig('uniform_distribution_results/task1.png')
    plt.show()

def task_2(intervals, hist_colors, fit_colors):
    def generate_multiple_groups(a, b, groups=1000, size=1000):
        data = np.random.uniform(a, b, (groups, size))
        u_values = np.mean(data, axis=1)
        return u_values

    plt.figure(figsize=(12, 10))

    for i, (a, b) in enumerate(intervals):
        u_values = generate_multiple_groups(a, b)
        plt.subplot(2, 2, i + 1)
        plot_histogram_with_normal_fit(u_values, hist_colors[i], fit_colors[i],a ,b)

    plt.tight_layout()
    plt.savefig('uniform_distribution_results/task2.png')
    plt.show()

def task_3(intervals, hist_colors, fit_colors):
    def generate_multiple_groups(a, b, groups=1000, size=1000):
        data = np.random.uniform(a, b, (groups, size))
        u_values = np.mean(data, axis=1)
        return u_values
    
    def standardize_to_normal(u_values):
        mean_u = np.mean(u_values)
        std_u = np.std(u_values)
        v_values = (u_values - mean_u) / std_u
        return v_values

    def plot_v_histogram(v_values, hist_color, fit_color,a ,b):
        plt.hist(v_values, bins=30, edgecolor='black', alpha=0.7, color=hist_color, density=True)
        x = np.linspace(-4, 4, 1000)
        pdf = (1 / np.sqrt(2 * np.pi)) * np.exp(-0.5 * x ** 2)
        plt.plot(x, pdf, color=fit_color, lw=2, label='Fit (Standard Normal)')

        plt.title(f"Standard Normal Distribution under interval [{a}, {b}] with Fit Line")
        plt.xlabel("V")
        plt.ylabel("Density")
        plt.grid(True)

    plt.figure(figsize=(12, 10))

    for i, (a, b) in enumerate(intervals):
        u_values = generate_multiple_groups(a, b)
        v_values = standardize_to_normal(u_values)
        plt.subplot(2, 2, i + 1)
        plot_v_histogram(v_values, hist_colors[i], fit_colors[i], a, b)

    plt.tight_layout()
    plt.savefig('uniform_distribution_results/task3.png')
    plt.show()

task_1(intervals, hist_colors, fit_colors)
task_2(intervals, hist_colors, fit_colors)
task_3(intervals, hist_colors, fit_colors)
