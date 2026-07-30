# B1 best.pt 泛化能力测试报告

**Checkpoint**: `best.pt`  
**训练时指标**: val_acc=0.883, val_bal=0.875, val_f1=0.862

**外部测试集**: `D:\projects\codes\voice_models\Retrieval-based-Voice-Conversion-WebUI\data\IPhone`  
**总样本数**: 2978  
**类别分布**: {'Neutral': 852, 'Curbing': 515, 'Overdrive': 554, 'Edge': 1057}

## 整体指标

- **Accuracy**: 86.33%
- **Balanced Accuracy**: 85.41%
- **Macro-F1**: 84.94%

## Per-class metrics

| mode | precision | recall | f1 | support |
|---|---|---|---|---|
| Neutral | 88.42% | 96.83% | 92.44% | 852 |
| Curbing | 80.43% | 87.77% | 83.94% | 515 |
| Overdrive | 78.10% | 72.74% | 75.33% | 554 |
| Edge | 92.14% | 84.30% | 88.04% | 1057 |

## 混淆矩阵 (行=真实, 列=预测)

```text
                Neutral    Curbing  Overdrive       Edge
  Neutral           825         21          4          2
  Curbing            30        452         13         20
  Overdrive          74         23        403         54
  Edge                4         66         96        891
```

## 推理耗时

- 总耗时: 178.5s
- 单条: 59.9ms/wav
- GPU: cuda