# API Contract Validator Skill

自动校验 API 响应是否符合预期 Schema：字段存在、类型正确、格式匹配、范围合规。

## 用法

```python
from scripts.contract_validator import ContractValidator
schema = {
    'required': ['id', 'name'],
    'types': {'id': 'int', 'name': 'str'},
    'patterns': {'email': r'^.+@.+\\..+$'}
}
result = ContractValidator().validate(api_response, schema)
```

```bash
python scripts/contract_validator.py response.json schema.json
```

## 赞助

- 爱发电: https://ifdian.net/a/leisure1994

## License

MIT
