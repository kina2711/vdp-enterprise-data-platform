# Định vị bắt buộc của dự án và README cuối

**Mã quyết định:** DEC-POS-001  
**Phiên bản:** 1.0  
**Ngày xác nhận:** 16/07/2026  
**Owner:** Chủ dự án  
**Trạng thái:** Đã xác nhận — bắt buộc áp dụng  
**Phạm vi:** Root `README.md`, architecture overview, release note, portfolio case study, demo script và mọi nội dung giới thiệu công khai.

## 1. Tuyên bố định vị chuẩn

VDP Enterprise Data Platform là **một hệ thống greenfield độc lập do chủ dự án tự phân tích, thiết kế và xây dựng mới** để học tập, nghiên cứu, làm portfolio và mô phỏng thực hành Enterprise Data Platform.

Hệ thống cũ chỉ được sử dụng như **bộ khung tham chiếu** để:

- hiểu domain và hành trình nghiệp vụ;
- nhận diện entity, relationship và business-rule hypothesis;
- nghiên cứu anti-pattern, bottleneck và rủi ro vận hành;
- hình thành yêu cầu cho synthetic scenario;
- giải thích vì sao kiến trúc mới đưa ra những quyết định nhất định.

Hệ thống mới **không phải**:

- dự án migration dữ liệu hoặc workload từ hệ thống cũ;
- dự án thay thế, successor hay cutover hệ thống cũ;
- dự án modernization tại chỗ;
- dự án “đập đi xây lại” một production system đang vận hành;
- phiên bản nâng cấp chính thức của estate cũ;
- bằng chứng rằng hệ thống đã được triển khai production tại doanh nghiệp cũ.

## 2. Ranh giới kỹ thuật chứng minh tính độc lập

- Runtime, test, demo, dashboard và benchmark chỉ dùng dữ liệu synthetic được tạo độc lập.
- Không copy, perturb, anonymize rồi tái sử dụng dòng dữ liệu thật.
- Schema đích không bắt buộc giữ nguyên table/view/daily/full/7days/pivot của legacy estate.
- Source model, event model, contract, pipeline, data model, metric, dashboard và control được thiết kế mới.
- Mọi lựa chọn công nghệ phải dựa trên business capability, NFR, trade-off và capacity của dự án mới.
- Legacy output chỉ được dùng làm evidence để reverse-engineer intent; không mặc nhiên là acceptance truth.

## 3. Câu mở đầu bắt buộc cho README cuối

README cuối phải truyền đạt tương đương nội dung sau, có thể biên tập văn phong nhưng không được đổi nghĩa:

> Đây là một Enterprise Data Platform greenfield do tôi tự thiết kế và xây dựng cho mục đích học tập, nghiên cứu và portfolio. Dự án sử dụng hiểu biết về domain và các bài học kiến trúc rút ra từ một hệ thống tham chiếu để thiết kế một giải pháp mới, độc lập và chỉ vận hành bằng dữ liệu synthetic. Đây không phải dự án migration, thay thế hay xây lại hệ thống tham chiếu.

## 4. Cách mô tả được phép

- “Được thiết kế mới dựa trên hiểu biết domain rút ra từ hệ thống tham chiếu.”
- “Tái hiện các bài toán enterprise bằng synthetic data và contract độc lập.”
- “Phân tích anti-pattern của hiện trạng tham chiếu để đưa ra quyết định kiến trúc mới.”
- “Mô phỏng end-to-end data platform trong phạm vi portfolio/research.”
- “Business rule được tái dựng, kiểm chứng và định nghĩa lại trong platform mới.”

## 5. Cách mô tả bị cấm

- “Đã migrate hệ thống cũ sang lakehouse.”
- “Đã thay thế data warehouse của công ty.”
- “Đây là phiên bản mới của hệ thống production cũ.”
- “Đã chuyển dữ liệu thật từ ERP/CRM cũ sang platform mới.”
- “Đập đi xây lại kiến trúc cũ.”
- Bất kỳ câu nào khiến người đọc hiểu rằng project owner được doanh nghiệp giao thực hiện migration/cutover production nếu không có bằng chứng và thẩm quyền tương ứng.

## 6. Cấu trúc tối thiểu của root README cuối

1. Tuyên bố greenfield và mục đích dự án.
2. Problem statement và domain được mô phỏng.
3. Phạm vi và ngoài phạm vi, gồm tuyên bố không migration/replacement.
4. Kiến trúc và data flow của hệ thống mới.
5. Synthetic-data boundary và cách tái sinh dữ liệu.
6. Các capability: ingestion/CDC, storage, transformation, governance, DataOps, semantic, BI và AI-ready.
7. Quyết định kiến trúc, trade-off và những thành phần cố ý không chọn.
8. Cách chạy clean machine.
9. Test, reconciliation, security, observability, backup/DR evidence.
10. Dashboard/use case và business decision được hỗ trợ.
11. Giới hạn, assumption và những gì chưa phải production deployment.
12. Sơ đồ repository, tài liệu liên kết và release status.

## 7. Acceptance criteria

- [ ] README dùng rõ từ “greenfield”, “tự thiết kế và xây dựng mới”, “độc lập” và “synthetic data”.
- [ ] README ghi rõ không phải migration, replacement, successor, cutover hoặc rebuild.
- [ ] Không có câu tuyên bố đã chuyển real data/workload sang hệ thống mới.
- [ ] Sơ đồ kiến trúc chỉ mô tả target system mới; legacy estate nếu xuất hiện phải nằm trong mục “nguồn tham chiếu nghiên cứu”.
- [ ] Portfolio case study phân biệt `bằng chứng quan sát từ reference` với `quyết định/implementation do chủ dự án xây mới`.
- [ ] Demo chạy độc lập mà không cần `VDP_Base/dataset/**`, credential hoặc infrastructure của hệ thống cũ.
- [ ] Release review kiểm tra consistency của README, architecture docs, screenshots và lời giới thiệu portfolio.

## 8. Truy vết

| Yêu cầu | Artifact chịu trách nhiệm | Gate kiểm tra |
|---|---|---|
| Định vị greenfield | Root `README.md` | M04 draft và M17 final review |
| Không migration/replacement | `README.md`, release note, portfolio case study | M17 release gate |
| Synthetic-only | Generator provenance test, CI path guard, README | M05, M15, M17 |
| Kiến trúc độc lập | ADR, architecture diagram, data model | Phase 2/3/5 review |
| Không claim production sai | Portfolio case study và demo script | Architecture/governance release review |

