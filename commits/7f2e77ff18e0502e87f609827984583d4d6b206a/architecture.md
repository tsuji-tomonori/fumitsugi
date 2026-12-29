# 業務パッケージ間の依存

Pythonのインポートから生成した参照関係。

```mermaid
flowchart TD
    backend --> agent
    backend --> database
    backend --> model
    frontend --> model
```
