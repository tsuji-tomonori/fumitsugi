# データベース定義

```sql
CREATE TABLE IF NOT EXISTS entries (
    kind varchar(32) NOT NULL,
    id varchar(100) NOT NULL,
    version bigint NOT NULL,
    payload text NOT NULL,
    PRIMARY KEY (kind, id)
)
```

[レコード種別ごとの読み書き](crud.md)
