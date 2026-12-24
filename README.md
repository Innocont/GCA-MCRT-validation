# GCA-MCRT Model Validation Data 

## English documentation

This benchmark package compares GPU BMCRT with the published Tracer and SolTrace results for cases C2.1 and C2.2. Both cases use the same 522-mirror field and Buie sunshape. Solar elevation and north-clockwise azimuth are 78° and 180° for C2.1, and 22° and 76° for C2.2.

| Path | Contents |
| --- | --- |
| `case_details/Parameter_list.xlsx` | Published inputs and settings for the GPU BMCRT runs |
| `case_details/Round3_layout.csv` | Author-supplied mirror centers and focal lengths in metres, in original row order |
| `results/tracer/summary.csv` | Original Tracer Round C power summary |
| `results/soltrace/summary.csv` | Original SolTrace Round C power summary |
| `results/bmcrt/summary.csv` | GPU BMCRT field-wide power terms, including receiver incident power `Qinc (kW)` |
| `results/bmcrt/C2.1_heliostats.csv` and `C2.2_heliostats.csv` | 522 records per case, with per-mirror efficiencies and powers in kW, including each mirror's contribution to receiver incident power `Qinc` |
| `comparison/Optical_efficiency_comparison.csv` | Four efficiencies for each model and case, and BMCRT differences in percentage points |
| `comparison/calculate_efficiencies.py` | Standard-library Python script that regenerates the comparison CSV |

Run `python comparison/calculate_efficiencies.py` from the package folder to reproduce the comparison. The script selects C2.1 and C2.2 from the original summaries, which also contain C1.1 and C1.2 and retain the published `Effective rays` field.

### Source and citation

Wang, Y., Potter, D., Asselineau, C.-A., Corsi, C., Wagner, M., Caliot, C., Piaud, B., Blanco, M., Kim, J.-S., and Pye, J. (2020). Verification of optical modelling of sunshape and surface slope error for concentrating solar power systems. *Solar Energy*, 195, 461–474. https://doi.org/10.1016/j.solener.2019.11.035

The [Wang et al. optics-verification repository](https://github.com/anustg/optics-verification) provides the original [heliostat layout and focal lengths](https://github.com/anustg/optics-verification/blob/master/case_details/Round3_layout.csv), [Tracer power summary](https://github.com/anustg/optics-verification/blob/master/results/data/C/tracer/summary.csv), and [SolTrace power summary](https://github.com/anustg/optics-verification/blob/master/results/data/C/soltrace/summary.csv).

### Third-party data

The original heliostat layout and the Tracer and SolTrace
power summaries are included solely to facilitate model
validation, comparison, and reproducibility. All rights
to these third-party data remain with their respective
rights holders.

If requested by the rights holders, the corresponding
files will be removed and replaced with links to the
original data sources.

## 中文说明

本数据包对比 C2.1 和 C2.2 工况下的 GPU BMCRT、Tracer 和 SolTrace 结果。两个工况使用同一套 522 面定日镜及 Buie 太阳形状。C2.1 的太阳高度角和方位角分别为 78° 和 180°，C2.2 分别为 22° 和 76°。方位角从正北顺时针计量。

| 文件 | 内容 |
| --- | --- |
| [实验参数表](case_details/Parameter_list.xlsx) | 论文基准参数和 GPU BMCRT 的运行设置 |
| [原始镜场坐标](case_details/Round3_layout.csv) | 522 面镜的镜心坐标和焦距，单位为米，保留作者原始顺序 |
| [Tracer 功率汇总](results/tracer/summary.csv) · [SolTrace 功率汇总](results/soltrace/summary.csv) | 作者公开的 Round C 全场功率及损失项，单位为 kW |
| [BMCRT 功率汇总](results/bmcrt/summary.csv) | 全场功率及损失项，含接收器入射功率 `Qinc (kW)` |
| [C2.1 逐镜结果](results/bmcrt/C2.1_heliostats.csv) · [C2.2 逐镜结果](results/bmcrt/C2.2_heliostats.csv) | 每个工况 522 条 GPU 计算记录，含逐镜效率、功率及各镜贡献的接收器入射功率 `Qinc`，功率单位为 kW |
| [光学效率对照表](comparison/Optical_efficiency_comparison.csv) | 三种模型的四项光学效率，以及 BMCRT 相对两组参考的百分点差 |
| [复核脚本](comparison/calculate_efficiencies.py) | 根据全场功率重生成效率对照表 |

在数据包根目录运行命令可重生成对照表。

~~~sh
python comparison/calculate_efficiencies.py
~~~

脚本从原始汇总表选取 C2.1 和 C2.2。作者的原始文件也包含 C1.1 和 C1.2，并保留原有的 `Effective rays` 字段。

原始数据来自 Wang 等（2020）的 [optics-verification 仓库](https://github.com/anustg/optics-verification)。可直接查看 [镜场坐标与逐镜焦距](https://github.com/anustg/optics-verification/blob/master/case_details/Round3_layout.csv)、[Tracer 原始功率](https://github.com/anustg/optics-verification/blob/master/results/data/C/tracer/summary.csv) 和 [SolTrace 原始功率](https://github.com/anustg/optics-verification/blob/master/results/data/C/soltrace/summary.csv)。正式文献引用见英文说明。

### 第三方数据声明

原始定日镜场布局及 Tracer 和 SolTrace 功率汇总数据
仅为方便模型验证、结果对比及研究复现而收录。
上述第三方数据的相关权利仍归各自权利人所有。

如相关权利人要求移除这些文件，本仓库将删除相应文件，
并以原始数据来源链接替代。





## 双语公式换算 / Bilingual efficiency calculations

各效率按**全场逐阶段功率比**计算。以下用 SolTrace C2.1 的原始功率值演示，所有功率项的单位均为 kW。

Each efficiency is calculated from the ratio of field-wide powers at the relevant stages. The worked example uses the original SolTrace C2.1 values. All power terms are in kW.

| 符号 / Symbol | 中文含义 | English definition |
| --- | --- | --- |
| $Q_{\rm all}$ | 全场理论入射功率 | Theoretical incident power on the field |
| $Q_{\rm shade+cos}$ | 余弦与阴影联合损失 | Combined cosine and shading loss |
| $Q_{\rm block}$ | 遮挡损失 | Blocking loss |
| $Q_{\rm field\_abs}$ | 镜面吸收损失 | Power absorbed by the mirrors |
| $Q_{\rm spil}$ | 溢出损失 | Spillage loss |
| $Q_{\rm refl}$ | 接收器反射功率 | Power reflected by the receiver |
| $Q_{\rm abs}$ | 接收器吸收功率 | Power absorbed by the receiver |
| $Q_{\rm inc}$ | 接收器入射功率 | Power incident on the receiver |

### 接收器入射功率 / Receiver incident power

接收器入射功率由接收器吸收功率与接收器反射功率相加得到。BMCRT 的全场及逐镜 CSV 均按此式填写新增的 `Qinc` 列。

Receiver incident power is calculated by adding the power absorbed and reflected by the receiver. The BMCRT field-wide and per-mirror CSV files report this sum in the `Qinc` column.

$$
\boxed{Q_{\rm inc}=Q_{\rm abs}+Q_{\rm refl}}
$$

以 SolTrace C2.1 为例 / For SolTrace C2.1

$$
Q_{\rm inc}=32{,}635+3{,}630=36{,}265\;\mathrm{kW}.
$$

### 1. 余弦与阴影联合效率 / Combined cosine and shading efficiency

全场理论入射功率扣除余弦与阴影联合损失后，占理论入射功率的比例。

The fraction of theoretical incident power remaining after the combined cosine and shading loss.

$$
\eta_{\rm cos,sha}
= \frac{Q_{\rm all} - Q_{\rm shade+cos}}{Q_{\rm all}}
= \frac{52{,}200 - 8{,}221}{52{,}200}
= 84.2510\%.
$$

### 2. 遮挡效率 / Blocking efficiency

扣除余弦与阴影联合损失、镜面吸收损失后，反射功率中通过遮挡检验的比例。

The fraction of reflected power that remains after blocking, with the combined cosine and shading loss and mirror absorption accounted for upstream.

$$
\eta_{\rm blo}
= 1 - \frac{Q_{\rm block}}{Q_{\rm all} - Q_{\rm shade+cos} - Q_{\rm field\_abs}}
= 1 - \frac{564}{52{,}200 - 8{,}221 - 2{,}199}
= 98.6501\%.
$$

### 3. 截获效率 / Interception efficiency

截获效率为接收器入射功率占接收器入射功率与溢出功率之和的比例。

Interception efficiency divides receiver incident power by the sum of receiver incident power and spillage.

$$
\eta_{\rm int}
= \frac{Q_{\rm inc}}{Q_{\rm inc} + Q_{\rm spil}}
= \frac{36{,}265}{36{,}265 + 4{,}950}
= 87.9898\%.
$$

### 4. 瞬时光学效率 / Instantaneous optical efficiency

瞬时光学效率为接收器入射功率除以全场理论入射功率。镜面吸收计入光学损失。

Instantaneous optical efficiency is receiver incident power divided by theoretical field input power. Mirror absorption is included as an optical loss.

$$
\eta_{\rm opt}
= \frac{Q_{\rm inc}}{Q_{\rm all}}
= \frac{36{,}265}{52{,}200}
= 69.4732\%.
$$

### Wang 等的总效率与瞬时光学效率 / Wang et al.'s overall efficiency and instantaneous optical efficiency

Wang 等（2020）将 *overall efficiency* 定义为接收器吸收功率除以全场理论入射功率。Round C 设定接收器吸收率为 0.90。在这一设定下，瞬时光学效率乘以 0.90 得到总效率，从总效率反推瞬时光学效率则应除以 0.90。

Wang et al. (2020) define *overall efficiency* as receiver absorbed power divided by theoretical field input power. Round C uses a receiver absorptivity of 0.90. With this setting, multiplying instantaneous optical efficiency by 0.90 gives overall efficiency. Dividing overall efficiency by 0.90 gives the corresponding instantaneous optical efficiency.

$$
\eta_{\rm overall}=\frac{Q_{\rm abs}}{Q_{\rm all}}
=\frac{Q_{\rm inc}}{Q_{\rm all}}\times 0.90
=\eta_{\rm opt}\times 0.90,\qquad
\eta_{\rm opt}=\frac{\eta_{\rm overall}}{0.90}.
$$

下表按 Wang 等公开的功率汇总计算。总效率直接取 $Q_{\rm abs}/Q_{\rm all}$，瞬时光学效率直接取 $(Q_{\rm abs}+Q_{\rm refl})/Q_{\rm all}$。公布的吸收与反射功率之比可能略偏离名义吸收率，因此按 0.90 反推时会出现小幅差异。

The values below are calculated from the published power summaries. Overall efficiency is calculated directly as $Q_{\rm abs}/Q_{\rm all}$, and instantaneous optical efficiency as $(Q_{\rm abs}+Q_{\rm refl})/Q_{\rm all}$. Dividing overall efficiency by 0.90 can give slightly different values because the reported absorbed fraction can differ slightly from the nominal absorptivity.

| 工况 / Case | 模型 / Model | 总效率 / Overall efficiency | 瞬时光学效率 / Instantaneous optical efficiency |
| --- | --- | ---: | ---: |
| C2.1 | SolTrace | 62.5192% | 69.4732% |
| C2.1 | Tracer | 62.4947% | 69.4364% |
| C2.2 | SolTrace | 43.5977% | 48.4425% |
| C2.2 | Tracer | 43.5543% | 48.3936% |

SolTrace C2.1 的原始功率分项合计为 52,199 kW，理论入射功率为 52,200 kW。换算保留作者公布的数值。CSV 对照表保留有符号的百分点差（pp），即 BMCRT 效率百分数减去参考模型效率百分数。论文表格使用 BMCRT 与 SolTrace 差值的绝对值，再保留两位小数。

The SolTrace C2.1 power components sum to 52,199 kW, with a published theoretical input of 52,200 kW. The calculations use the published values. The comparison CSV reports signed differences in percentage points (pp), calculated as BMCRT efficiency in percent minus the corresponding reference efficiency in percent. The manuscript reports the absolute difference between BMCRT and SolTrace, rounded to two decimal places.
