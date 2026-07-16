# Mẫu yêu cầu Waiver

## 1. Metadata

| Thuộc tính | Giá trị |
|---|---|
| Waiver ID | `WVR-YYYY-NNN` |
| Work Package | `WP-XXX` |
| Control/Requirement | |
| Requestor | |
| Control owner | |
| Approver | |
| Requested date | `YYYY-MM-DD` |
| Effective date | `YYYY-MM-DD` |
| Expiry date | `YYYY-MM-DD` |
| Status | `PROPOSED` |

## 2. Sai lệch được yêu cầu

<!-- Mô tả chính xác control nào không đạt; không dùng mô tả chung chung. -->

## 3. Lý do và nguyên nhân gốc

## 4. Phương án đã xem xét

| Phương án | Ưu điểm | Nhược điểm | Lý do không chọn |
|---|---|---|---|

## 5. Đánh giá tác động

| Khía cạnh | Tác động | Probability | Severity |
|---|---|---|---|
| Correctness | | | |
| Security/Privacy | | | |
| Data quality | | | |
| Availability/Recovery | | | |
| Cost/Timeline | | | |
| Consumer/Business | | | |

## 6. Compensating controls

| Control | Owner | Cách kiểm chứng | Tần suất | Evidence |
|---|---|---|---|---|

## 7. Điều kiện đóng

- Remediation bắt buộc:
- Owner:
- Target date:
- Evidence cần có:

## 8. Liên kết và dependency

- Risk ID:
- ADR/Decision:
- Issue/Task:
- Affected deliverables:
- Affected consumers:

## 9. Xác nhận control không thể waiver

- [ ] Không liên quan sử dụng dữ liệu thật cho runtime/test/demo.
- [ ] Không liên quan commit secret hoặc credential.
- [ ] Không bỏ qua critical security/privacy control.
- [ ] Không công bố metric owner-blocked là certified.
- [ ] Không tuyên bố test pass trái với evidence.

Nếu bất kỳ mục nào không được đánh dấu, waiver phải `REJECTED`.

## 10. Approval

- Decision: `APPROVED | REJECTED | NEED_MORE_INFORMATION`
- Conditions:
- Approver:
- Decision date:
- Signature/Reference:

## 11. Closure

- Closure status: `ACTIVE | CLOSED | EXPIRED`
- Closed by:
- Closed date:
- Closure evidence:

