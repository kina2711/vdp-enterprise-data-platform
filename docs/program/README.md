# Quản trị thực thi chương trình

Thư mục này chứa bộ kiểm soát public, trung lập về công cụ để vận hành các Work Package của VDP Enterprise Data Platform.

## Thành phần

| Artifact | Mục đích |
|---|---|
| `execution-handbook.md` | Policy về state, DoR, DoD, WIP, waiver, escalation, evidence và gate |
| `templates/work-package-status.md` | Mẫu trạng thái cho từng Work Package |
| `templates/waiver-request.md` | Mẫu xin chấp nhận sai lệch có thời hạn |
| `templates/gate-review.md` | Mẫu review và phê duyệt quality gate |
| `status/WP-010.md` | Status artifact đầu tiên áp dụng policy |
| `status/WP-011.md` | Hồ sơ DoR và trạng thái thực thi của Repository Runtime Scaffold |
| `gates/R0-G1.md` | Gate review của WP-010 |
| `gates/R0-G2.md` | Gate review của WP-011; chờ Project Owner quyết định |

## Quy trình sử dụng

1. Sao chép status template cho Work Package mới.
2. Đánh giá DoR trước khi tạo implementation artifact.
3. Cập nhật state và evidence trong quá trình thực thi.
4. Dùng waiver template nếu có sai lệch được phép.
5. Đánh giá DoD và lập gate review.
6. Chỉ sau khi gate được phê duyệt mới chuyển package sang `DONE`.

Validator standalone:

```powershell
python scripts/governance/validate_execution_governance.py
```

Unit test:

```powershell
python -m unittest discover -s tests/unit/governance -p "test_*.py" -v
```
