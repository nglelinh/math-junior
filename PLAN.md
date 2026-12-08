# Kế hoạch khoá Toán phổ thông lớp 6–12 (math-junior)

Repo: `nglelinh/math-junior`. Trạng thái: mới có khung từ course template, chưa có bài học. Tệp này là bản kế hoạch nháp để duyệt, chưa phải nội dung.

## 1. Mục tiêu

Học xong khoá, học sinh:

1. Nắm đủ nội dung môn Toán của Chương trình GDPT 2018 từ lớp 6 đến lớp 12, theo ba mạch: **Số và Đại số**, **Hình học và Đo lường**, **Thống kê và Xác suất**.
2. Hiểu *vì sao* trước khi học *làm thế nào*: mỗi khái niệm có một hình ảnh hoặc chuyển động đi kèm (phân số là phần của một thanh, phương trình là cái cân, đạo hàm là độ dốc của tiếp tuyến, tích phân là diện tích tích luỹ).
3. Giải được các dạng bài chuẩn của từng lớp bằng lời giải ngắn, trình bày rõ ràng, và tự kiểm tra kết quả.
4. Dùng toán cho bài toán thực tế: tiền, tỉ lệ, đo đạc, dữ liệu, xác suất, tối ưu.
5. Có đường đi tiếp lên toán đại học qua các khoá Giải tích, Đại số tuyến tính, Xác suất thống kê, Toán rời rạc và Math Enthusiast.

## 2. Đối tượng

- Học sinh THCS (lớp 6–9) và THPT (lớp 10–12) tự học hoặc học thêm ở nhà.
- Phụ huynh, giáo viên cần một tài liệu trực quan để giảng lại.
- Người lớn muốn ôn toán phổ thông trước khi học toán đại học.

Điều kiện đầu vào: biết bốn phép tính với số tự nhiên (hết lớp 5). Mỗi lớp giả định đã học các lớp trước; bài nào dùng kiến thức cũ thì ghi rõ bài cần xem lại.

## 3. Cách học

- **Trực giác và hình động trước, công thức sau.** Mỗi bài mở đầu bằng một tình huống hoặc một hình động, rồi mới gọi tên khái niệm. Công thức xuất hiện như phần tóm tắt điều vừa thấy.
- **Nhiều Minh hoạ tương tác.** Mỗi chương có ít nhất một Minh hoạ (kéo, thả, thanh trượt, bấm từng bước). Minh hoạ dùng lại giữa các lớp (trục số, mặt phẳng toạ độ, bảng dữ liệu) để học sinh quen một công cụ dùng suốt khoá.
- **Ví dụ giải mẫu ngắn.** Mỗi bài 2–4 ví dụ, mỗi ví dụ vài dòng, số liệu đã kiểm tra. Ưu tiên ví dụ thực tế gần gũi với học sinh Việt Nam (tiền điện, giá vé, chiều cao lớp học, bản đồ, thể thao).
- **Bài tập có đáp án** trong `<details>`, chia ba mức: nhận biết, thông hiểu, vận dụng.
- **Khối đóng khung** cho mọi điều cần nhớ: định nghĩa, định lí, quy tắc, ghi nhớ (theo `AGENTS.md`).
- **Reel ngắn** (Manim, dọc 9:16, từ 3 phút trở lên, 80% thời lượng là hình động), làm bản không tiếng trước, lồng tiếng Việt sau.
- Khung một bài: mục tiêu → tình huống mở đầu → ý chính → định nghĩa/định lí (đóng khung) → ví dụ giải mẫu → Minh hoạ → reel (nếu có) → bài tập → tóm tắt.

Ngôn ngữ: viết bằng tiếng Việt, dùng đúng thuật ngữ của sách giáo khoa GDPT 2018 (ví dụ: "định lí Pythagore", "định lí Thalès", "định lí Viète", "parabola"). Bản tiếng Anh: xem mục 9.

## 4. Cấu trúc khoá

- Mỗi lớp là một phần trong `_data/course_parts.yml` (7 phần: Lớp 6 … Lớp 12).
- Chương đánh số hai chữ số `CC`, liên tục trên toàn khoá (01 → 57). Chương `00` của template sẽ được viết lại thành "Hướng dẫn học khoá này" (1 bài) hoặc xoá.
- Bài học: `contents/vi/chapterCC/_posts/YYYY-MM-DD-CC_LL_Ten_Bai.md`, `order: LL`.
- Minh hoạ: `interactives/chapterCC/<ten>.html`. Reel: `manim/reels/<ten>.py`, video nén ở `public/videos/reels/`.

Bản đề xuất cho `_data/course_parts.yml` (chưa sửa tệp, chờ duyệt):

```yaml
parts:
  - title_vi: "Lớp 6"
    title_en: "Grade 6"
    chapters: [1, 2, 3, 4, 5, 6, 7]
  - title_vi: "Lớp 7"
    title_en: "Grade 7"
    chapters: [8, 9, 10, 11, 12, 13, 14, 15]
  - title_vi: "Lớp 8"
    title_en: "Grade 8"
    chapters: [16, 17, 18, 19, 20, 21, 22, 23, 24]
  - title_vi: "Lớp 9"
    title_en: "Grade 9"
    chapters: [25, 26, 27, 28, 29, 30, 31, 32, 33]
  - title_vi: "Lớp 10"
    title_en: "Grade 10"
    chapters: [34, 35, 36, 37, 38, 39, 40, 41, 42]
  - title_vi: "Lớp 11"
    title_en: "Grade 11"
    chapters: [43, 44, 45, 46, 47, 48, 49, 50, 51]
  - title_vi: "Lớp 12"
    title_en: "Grade 12"
    chapters: [52, 53, 54, 55, 56, 57]
```

## 5. Tổng quan

| Phần | Chương | Số chương | Số bài | Số reel | Số Minh hoạ |
|---|---|---|---|---|---|
| Lớp 6 | 01–07 | 7 | 30 | 5 | 9 |
| Lớp 7 | 08–15 | 8 | 35 | 5 | 9 |
| Lớp 8 | 16–24 | 9 | 32 | 5 | 9 |
| Lớp 9 | 25–33 | 9 | 32 | 5 | 9 |
| Lớp 10 | 34–42 | 9 | 28 | 5 | 10 |
| Lớp 11 | 43–51 | 9 | 33 | 5 | 10 |
| Lớp 12 | 52–57 | 6 | 19 | 5 | 8 |
| **Tổng** | 01–57 | **57** | **209** | **35** | **64** |

Ký hiệu mạch: **[SĐS]** Số và Đại số, **[HHĐL]** Hình học và Đo lường, **[TKXS]** Thống kê và Xác suất.
Ký hiệu liên kết học sâu (→): **GT** `calculus-self-learning`, **ĐSTT** `linear-algebra-self-learning`, **XSTK** `probability-and-statistics-self-learning`, **TRR** khoá Toán rời rạc (`discrete-mathematics-for-computer-science-iuh`), **ME** `math-enthusiast`.

---

## 6. Danh sách chương và bài

### Lớp 6 (chương 01–07)

#### Chương 01. Số tự nhiên [SĐS]

- `01_01_Tap_Hop_Va_So_Tu_Nhien`: tập hợp, phần tử, cách viết tập hợp; tập $\mathbb N$, hệ thập phân, số La Mã.
- `01_02_Phep_Tinh_Va_Luy_Thua`: bốn phép tính, tính chất; luỹ thừa với số mũ tự nhiên, nhân chia hai luỹ thừa cùng cơ số.
- `01_03_Thu_Tu_Thuc_Hien_Phep_Tinh`: thứ tự thực hiện phép tính, dấu ngoặc.
- `01_04_Chia_Het_Va_Dau_Hieu_Chia_Het`: quan hệ chia hết, ước và bội; dấu hiệu chia hết cho 2, 5, 3, 9. → TRR (đồng dư, số học modulo).
- `01_05_So_Nguyen_To`: số nguyên tố, hợp số, sàng Eratosthenes, phân tích ra thừa số nguyên tố. → ME (vô hạn số nguyên tố, giả thuyết Goldbach).
- `01_06_UCLN_Va_BCNN`: ước chung lớn nhất, bội chung nhỏ nhất, thuật toán Euclid; bài toán thực tế (xếp hàng, chia quà). → TRR (thuật toán Euclid).

#### Chương 02. Số nguyên [SĐS]

- `02_01_So_Nguyen_Am_Va_Truc_So`: số nguyên âm trong thực tế (nhiệt độ, độ cao, nợ), tập $\mathbb Z$, trục số, so sánh.
- `02_02_Cong_Tru_So_Nguyen`: cộng, trừ số nguyên trên trục số; quy tắc dấu ngoặc.
- `02_03_Nhan_Chia_So_Nguyen`: nhân, chia hết số nguyên, quy tắc dấu.
- `02_04_Boi_Va_Uoc_Cua_So_Nguyen`: bội và ước của một số nguyên.

#### Chương 03. Phân số và số thập phân [SĐS]

- `03_01_Phan_So_Va_Phan_So_Bang_Nhau`: phân số với tử, mẫu nguyên; tính chất cơ bản, rút gọn.
- `03_02_So_Sanh_Phan_So`: quy đồng mẫu, so sánh, hỗn số.
- `03_03_Phep_Tinh_Voi_Phan_So`: cộng, trừ, nhân, chia phân số; hai bài toán về phân số (tìm giá trị phân số của một số và ngược lại).
- `03_04_So_Thap_Phan`: số thập phân, so sánh và bốn phép tính.
- `03_05_Lam_Tron_Va_Uoc_Luong`: làm tròn số thập phân, ước lượng kết quả.
- `03_06_Ti_So_Va_Ti_So_Phan_Tram`: tỉ số, tỉ số phần trăm, bài toán phần trăm (giảm giá, lãi suất).

#### Chương 04. Hình phẳng trong thực tiễn [HHĐL]

- `04_01_Tam_Giac_Deu_Hinh_Vuong_Luc_Giac_Deu`: nhận biết, vẽ bằng thước và compa.
- `04_02_Chu_Nhat_Thoi_Binh_Hanh_Thang_Can`: đặc điểm cạnh, góc, đường chéo.
- `04_03_Chu_Vi_Va_Dien_Tich`: chu vi, diện tích các hình đã học; bài toán đo đạc thực tế.

#### Chương 05. Tính đối xứng của hình phẳng [HHĐL]

- `05_01_Hinh_Co_Truc_Doi_Xung`: trục đối xứng, gấp giấy.
- `05_02_Hinh_Co_Tam_Doi_Xung`: tâm đối xứng, quay nửa vòng.
- `05_03_Doi_Xung_Trong_Thuc_Tien`: đối xứng trong tự nhiên, kiến trúc, hoa văn.

#### Chương 06. Những hình hình học cơ bản [HHĐL]

- `06_01_Diem_Va_Duong_Thang`: điểm thuộc đường thẳng, ba điểm thẳng hàng, hai đường thẳng cắt nhau, song song.
- `06_02_Doan_Thang_Va_Do_Dai`: đoạn thẳng, độ dài, trung điểm.
- `06_03_Tia`: tia, hai tia đối nhau.
- `06_04_Goc_Va_So_Do_Goc`: góc, đo góc bằng thước đo góc; góc nhọn, vuông, tù, bẹt.

#### Chương 07. Dữ liệu và xác suất thực nghiệm [TKXS]

- `07_01_Thu_Thap_Va_Phan_Loai_Du_Lieu`: thu thập, phân loại, tính hợp lí của dữ liệu.
- `07_02_Bang_Thong_Ke_Va_Bieu_Do_Tranh`: bảng thống kê, biểu đồ tranh.
- `07_03_Bieu_Do_Cot_Va_Cot_Kep`: đọc, vẽ biểu đồ cột và cột kép.
- `07_04_Xac_Suat_Thuc_Nghiem`: kết quả có thể, sự kiện; xác suất thực nghiệm khi tung đồng xu, gieo xúc xắc. → XSTK.

**Reel lớp 6** (mỗi reel ≥ 3 phút, hình động là chính):
1. `sieve-of-eratosthenes`: lưới 1–100 sáng dần, các bội số bị gạch theo từng màu, số nguyên tố còn lại phát sáng; kết bằng phân tích thừa số thành cây.
2. `integers-on-number-line`: con trỏ đi trên trục số; cộng là bước tới, trừ là quay đầu; nhiệt kế và thang máy làm ví dụ.
3. `fraction-bars`: thanh phân số được cắt, ghép, quy đồng; cộng $\tfrac12+\tfrac13$ bằng cách chia lại thanh thành sáu phần.
4. `symmetry-mirror-and-spin`: hình gấp đôi qua trục, quay nửa vòng quanh tâm; hoa văn, chữ cái, logo.
5. `coin-flip-experiment`: tung đồng xu 1000 lần, tần số tương đối dao động rồi ổn định quanh 0,5.

**Minh hoạ lớp 6:** `number-line` (trục số kéo thả, dùng lại đến lớp 9), `sieve` (bấm từng số nguyên tố để gạch bội), `gcd-euclid` (hình chữ nhật cắt thành hình vuông), `fraction-bar` (chia và ghép thanh), `area-grid` (đếm ô vuông để tính diện tích), `symmetry-fold` (vẽ nửa hình, xem hình đối xứng), `angle-protractor` (đo góc), `bar-chart-builder` (nhập số liệu, vẽ biểu đồ cột), `coin-dice-sim` (mô phỏng tung đồng xu, gieo xúc xắc; dùng lại lớp 7–10).

### Lớp 7 (chương 08–15)

#### Chương 08. Số hữu tỉ [SĐS]

- `08_01_Tap_Hop_So_Huu_Ti`: số hữu tỉ, biểu diễn trên trục số, so sánh.
- `08_02_Cong_Tru_Nhan_Chia_So_Huu_Ti`: bốn phép tính và tính chất.
- `08_03_Luy_Thua_Cua_So_Huu_Ti`: luỹ thừa số mũ tự nhiên, các quy tắc.
- `08_04_Thu_Tu_Phep_Tinh_Va_Quy_Tac_Chuyen_Ve`: thứ tự phép tính, quy tắc chuyển vế.

#### Chương 09. Số thực [SĐS]

- `09_01_So_Thap_Phan_Vo_Han_Tuan_Hoan`: số thập phân hữu hạn, vô hạn tuần hoàn; đổi qua lại với phân số.
- `09_02_So_Vo_Ti_Va_Can_Bac_Hai_So_Hoc`: căn bậc hai số học; $\sqrt2$ là số vô tỉ. → ME (chứng minh $\sqrt2$ vô tỉ).
- `09_03_Tap_Hop_So_Thuc`: tập $\mathbb R$, trục số thực, giá trị tuyệt đối.
- `09_04_Lam_Tron_Va_Sai_So`: làm tròn theo độ chính xác cho trước.

#### Chương 10. Tỉ lệ thức và đại lượng tỉ lệ [SĐS]

- `10_01_Ti_Le_Thuc`: tỉ lệ thức, tính chất.
- `10_02_Day_Ti_So_Bang_Nhau`: tính chất dãy tỉ số bằng nhau, chia theo tỉ lệ.
- `10_03_Dai_Luong_Ti_Le_Thuan`: định nghĩa, tính chất, bài toán (giá tiền, bản đồ).
- `10_04_Dai_Luong_Ti_Le_Nghich`: định nghĩa, tính chất, bài toán (số người và thời gian làm việc).

#### Chương 11. Biểu thức đại số và đa thức một biến [SĐS]

- `11_01_Bieu_Thuc_Dai_So`: biểu thức số, biểu thức chữ, giá trị biểu thức.
- `11_02_Da_Thuc_Mot_Bien`: đa thức một biến, bậc, nghiệm.
- `11_03_Cong_Tru_Da_Thuc_Mot_Bien`: cộng, trừ đa thức.
- `11_04_Nhan_Da_Thuc_Mot_Bien`: nhân đa thức (mô hình diện tích hình chữ nhật).
- `11_05_Chia_Da_Thuc_Mot_Bien`: chia đa thức, phép chia có dư.

#### Chương 12. Góc và đường thẳng song song [HHĐL]

- `12_01_Goc_O_Vi_Tri_Dac_Biet_Tia_Phan_Giac`: góc kề bù, đối đỉnh; tia phân giác.
- `12_02_Hai_Duong_Thang_Song_Song`: các góc tạo bởi một đường thẳng cắt hai đường thẳng; dấu hiệu song song.
- `12_03_Tien_De_Euclid`: tiên đề Euclid, tính chất hai đường thẳng song song.
- `12_04_Dinh_Li_Va_Chung_Minh_Dinh_Li`: giả thiết, kết luận; viết một chứng minh hình học đầu tiên. → TRR (mệnh đề, suy luận).

#### Chương 13. Tam giác bằng nhau [HHĐL]

- `13_01_Tong_Cac_Goc_Trong_Tam_Giac`: tổng ba góc bằng $180^\circ$; bất đẳng thức tam giác.
- `13_02_Tam_Giac_Bang_Nhau_Canh_Canh_Canh`: hai tam giác bằng nhau, trường hợp c.c.c.
- `13_03_Truong_Hop_Cgc_Va_Gcg`: trường hợp c.g.c, g.c.g.
- `13_04_Tam_Giac_Vuong_Bang_Nhau`: các trường hợp bằng nhau của tam giác vuông.
- `13_05_Tam_Giac_Can_Va_Duong_Trung_Truc`: tam giác cân, đường trung trực của đoạn thẳng.
- `13_06_Quan_He_Goc_Canh_Duong_Xien_Hinh_Chieu`: quan hệ giữa góc và cạnh đối diện, đường vuông góc và đường xiên.
- `13_07_Cac_Duong_Dong_Quy_Trong_Tam_Giac`: trung tuyến, phân giác, trung trực, đường cao đồng quy; trọng tâm, trực tâm.

#### Chương 14. Hình khối trong thực tiễn [HHĐL]

- `14_01_Hinh_Hop_Chu_Nhat_Va_Hinh_Lap_Phuong`: mặt, cạnh, đỉnh; diện tích xung quanh, thể tích.
- `14_02_Lang_Tru_Dung_Tam_Giac_Tu_Giac`: lăng trụ đứng; diện tích xung quanh, thể tích; bài toán đóng hộp.

#### Chương 15. Dữ liệu và xác suất [TKXS]

- `15_01_Thu_Thap_Va_Phan_Loai_Du_Lieu`: dữ liệu định tính, định lượng; tính đại diện.
- `15_02_Bieu_Do_Hinh_Quat_Tron`: đọc và vẽ biểu đồ quạt tròn.
- `15_03_Bieu_Do_Doan_Thang`: biểu đồ đoạn thẳng, xu hướng theo thời gian.
- `15_04_Lam_Quen_Voi_Bien_Co`: biến cố chắc chắn, không thể, ngẫu nhiên.
- `15_05_Xac_Suat_Cua_Bien_Co`: xác suất của biến cố trong trò chơi đơn giản. → XSTK.

**Reel lớp 7:**
1. `sqrt2-irrational`: hình vuông cạnh 1, đường chéo được kẹp giữa các số thập phân ngày càng sát; dãy chữ số không lặp lại.
2. `proportion-machines`: cỗ máy tỉ lệ thuận (đồ thị là tia qua gốc) và tỉ lệ nghịch (hình chữ nhật diện tích cố định co giãn).
3. `polynomial-area-model`: nhân đa thức bằng các mảnh hình chữ nhật ghép lại.
4. `triangle-angle-sum`: xé ba góc tam giác ghép thành góc bẹt; tam giác biến dạng liên tục nhưng tổng góc giữ nguyên.
5. `concurrent-lines`: tam giác kéo biến dạng, ba trung tuyến, ba phân giác, ba trung trực luôn gặp nhau tại một điểm sáng.

**Minh hoạ lớp 7:** `decimal-expansion` (chia dài, phát hiện chu kì), `sqrt-zoom` (phóng to trục số quanh $\sqrt2$), `proportion-graph` (thanh trượt hệ số tỉ lệ), `algebra-tiles` (ghép miếng đa thức), `parallel-angles` (kéo đường cắt, xem các cặp góc bằng nhau), `triangle-congruence` (dựng tam giác từ c.c.c / c.g.c / g.c.g), `triangle-centers` (kéo đỉnh, xem trọng tâm, trực tâm, tâm đường tròn), `prism-net` (gấp mở lưới hình hộp, lăng trụ), `pie-chart-builder`.

### Lớp 8 (chương 16–24)

#### Chương 16. Đa thức nhiều biến [SĐS]

- `16_01_Don_Thuc_Va_Da_Thuc_Nhieu_Bien`: đơn thức, đa thức nhiều biến, thu gọn.
- `16_02_Phep_Tinh_Voi_Da_Thuc`: cộng, trừ, nhân, chia đa thức cho đơn thức.
- `16_03_Hang_Dang_Thuc_Binh_Phuong`: bình phương của tổng, hiệu; hiệu hai bình phương.
- `16_04_Hang_Dang_Thuc_Lap_Phuong`: lập phương của tổng, hiệu; tổng và hiệu hai lập phương.
- `16_05_Phan_Tich_Da_Thuc_Thanh_Nhan_Tu`: đặt nhân tử chung, dùng hằng đẳng thức, nhóm hạng tử.

#### Chương 17. Phân thức đại số [SĐS]

- `17_01_Phan_Thuc_Dai_So`: phân thức, điều kiện xác định, tính chất cơ bản.
- `17_02_Cong_Tru_Phan_Thuc`: quy đồng, cộng, trừ.
- `17_03_Nhan_Chia_Phan_Thuc`: nhân, chia, biến đổi biểu thức hữu tỉ.

#### Chương 18. Phương trình bậc nhất một ẩn [SĐS]

- `18_01_Phuong_Trinh_Bac_Nhat_Mot_An`: phương trình, nghiệm, cách giải (mô hình cái cân).
- `18_02_Giai_Bai_Toan_Bang_Cach_Lap_Phuong_Trinh`: các bước lập phương trình; bài toán chuyển động, năng suất, phần trăm.

#### Chương 19. Hàm số và đồ thị [SĐS]

- `19_01_Khai_Niem_Ham_So`: hàm số cho bằng bảng, công thức.
- `19_02_Mat_Phang_Toa_Do_Va_Do_Thi_Ham_So`: hệ trục toạ độ, đồ thị hàm số.
- `19_03_Ham_So_Bac_Nhat`: hàm số $y=ax+b$, đồ thị là đường thẳng.
- `19_04_He_So_Goc_Cua_Duong_Thang`: hệ số góc, hai đường thẳng song song, cắt nhau. → GT (độ dốc, đạo hàm).

#### Chương 20. Tứ giác [HHĐL]

- `20_01_Tu_Giac`: tứ giác, tổng các góc.
- `20_02_Hinh_Thang_Can`: tính chất, dấu hiệu nhận biết.
- `20_03_Hinh_Binh_Hanh`: tính chất, dấu hiệu nhận biết.
- `20_04_Hinh_Chu_Nhat_Hinh_Thoi_Hinh_Vuong`: tính chất, dấu hiệu nhận biết.

#### Chương 21. Định lí Thalès trong tam giác [HHĐL]

- `21_01_Dinh_Li_Thales`: định lí Thalès thuận, đảo; đo chiều cao bằng bóng nắng.
- `21_02_Duong_Trung_Binh_Cua_Tam_Giac`: đường trung bình, tính chất.
- `21_03_Tinh_Chat_Duong_Phan_Giac`: tính chất đường phân giác trong tam giác.

#### Chương 22. Tam giác đồng dạng và định lí Pythagore [HHĐL]

- `22_01_Tam_Giac_Dong_Dang`: khái niệm, tỉ số đồng dạng.
- `22_02_Cac_Truong_Hop_Dong_Dang`: ba trường hợp đồng dạng của tam giác.
- `22_03_Dinh_Li_Pythagore`: định lí thuận, đảo, ứng dụng đo đạc. → ME (các chứng minh định lí Pythagore).
- `22_04_Dong_Dang_Tam_Giac_Vuong`: các trường hợp đồng dạng của tam giác vuông.
- `22_05_Hinh_Dong_Dang`: hình đồng dạng phối cảnh (vị tự), hình đồng dạng trong thực tế.

#### Chương 23. Hình chóp đều [HHĐL]

- `23_01_Hinh_Chop_Tam_Giac_Deu`: đỉnh, cạnh, mặt; diện tích xung quanh, thể tích.
- `23_02_Hinh_Chop_Tu_Giac_Deu`: diện tích xung quanh, thể tích; kim tự tháp.

#### Chương 24. Dữ liệu và xác suất [TKXS]

- `24_01_Thu_Thap_Va_Phan_Loai_Du_Lieu`: các cách thu thập, kiểm tra tính hợp lí.
- `24_02_Bieu_Dien_Va_Phan_Tich_Du_Lieu`: chọn biểu đồ phù hợp, phát hiện biểu đồ gây hiểu lầm.
- `24_03_Ket_Qua_Co_The_Va_Ket_Qua_Thuan_Loi`: xác suất bằng tỉ số kết quả thuận lợi trên kết quả có thể.
- `24_04_Xac_Suat_Thuc_Nghiem_Va_Ly_Thuyet`: mối liên hệ hai loại xác suất khi số lần thử lớn. → XSTK (luật số lớn).

**Reel lớp 8:**
1. `identities-by-area`: $(a+b)^2$, $a^2-b^2$, $(a+b)^3$ được ghép từ hình vuông và khối lập phương.
2. `balance-equation`: phương trình là cái cân, mỗi bước giải là bỏ bớt cùng một lượng ở hai đĩa.
3. `slope-staircase`: đường thẳng $y=ax+b$ quay quanh trục khi kéo $a$, dịch khi kéo $b$; bậc thang hệ số góc.
4. `pythagoras-rearrange`: bốn tam giác vuông trượt trong hình vuông lớn để lộ $a^2+b^2=c^2$; thêm chứng minh bằng đồng dạng.
5. `thales-shadow`: tia nắng song song, cây và cái cọc cho tỉ lệ bóng; tính chiều cao kim tự tháp.

**Minh hoạ lớp 8:** `area-identity` (kéo $a$, $b$, xem hình vuông chia mảnh), `factor-tiles`, `balance-scale` (giải phương trình bậc nhất từng bước), `coordinate-plane` (mặt phẳng toạ độ dùng lại tới lớp 12), `line-slope` (thanh trượt $a$, $b$), `quadrilateral-explorer` (kéo đỉnh, phân loại tứ giác), `thales-parallel` (kéo đường song song, tỉ số cập nhật), `pythagoras-proof` (xếp hình), `pyramid-net`.

### Lớp 9 (chương 25–33)

#### Chương 25. Phương trình và hệ hai phương trình bậc nhất hai ẩn [SĐS]

- `25_01_Phuong_Trinh_Quy_Ve_Bac_Nhat`: phương trình tích, phương trình chứa ẩn ở mẫu.
- `25_02_Phuong_Trinh_Va_He_Bac_Nhat_Hai_An`: phương trình bậc nhất hai ẩn, nghiệm là đường thẳng; hệ hai phương trình.
- `25_03_Giai_He_Hai_Phuong_Trinh`: phương pháp thế, cộng đại số; dùng máy tính cầm tay. → ĐSTT (hệ phương trình tuyến tính).
- `25_04_Giai_Bai_Toan_Bang_Cach_Lap_He`: bài toán thực tế dẫn đến hệ.

#### Chương 26. Bất đẳng thức và bất phương trình bậc nhất một ẩn [SĐS]

- `26_01_Bat_Dang_Thuc`: thứ tự, tính chất bắc cầu, cộng, nhân.
- `26_02_Bat_Phuong_Trinh_Bac_Nhat_Mot_An`: cách giải, biểu diễn nghiệm trên trục số.

#### Chương 27. Căn bậc hai và căn bậc ba [SĐS]

- `27_01_Can_Bac_Hai_Va_Can_Thuc`: căn bậc hai, hằng đẳng thức $\sqrt{A^2}=\lvert A\rvert$.
- `27_02_Bien_Doi_Can_Thuc_Bac_Hai`: khai phương tích, thương; đưa thừa số ra ngoài dấu căn; trục căn thức.
- `27_03_Can_Bac_Ba`: căn bậc ba, căn thức bậc ba.

#### Chương 28. Hệ thức lượng trong tam giác vuông [HHĐL]

- `28_01_Ti_So_Luong_Giac_Cua_Goc_Nhon`: sin, cos, tan, cot; góc đặc biệt.
- `28_02_He_Thuc_Giua_Canh_Va_Goc`: giải tam giác vuông.
- `28_03_Ung_Dung_Do_Dac`: đo chiều cao, khoảng cách không tới được.

#### Chương 29. Đường tròn [HHĐL]

- `29_01_Mo_Dau_Ve_Duong_Tron`: đường tròn, tâm và trục đối xứng.
- `29_02_Cung_Va_Day`: cung, dây, góc ở tâm, số đo cung.
- `29_03_Do_Dai_Cung_Dien_Tich_Hinh_Quat`: độ dài cung, diện tích hình quạt, hình vành khuyên.
- `29_04_Vi_Tri_Tuong_Doi_Duong_Thang_Va_Duong_Tron`: cát tuyến, tiếp tuyến, tính chất hai tiếp tuyến cắt nhau.
- `29_05_Vi_Tri_Tuong_Doi_Hai_Duong_Tron`: cắt nhau, tiếp xúc, không giao nhau.

#### Chương 30. Đường tròn ngoại tiếp, nội tiếp và đa giác đều [HHĐL]

- `30_01_Goc_Noi_Tiep`: góc nội tiếp, liên hệ với góc ở tâm.
- `30_02_Duong_Tron_Ngoai_Tiep_Noi_Tiep_Tam_Giac`: dựng và tính bán kính.
- `30_03_Tu_Giac_Noi_Tiep`: định lí, dấu hiệu nhận biết.
- `30_04_Da_Giac_Deu_Va_Phep_Quay`: đa giác đều, phép quay giữ nguyên đa giác.

#### Chương 31. Hàm số $y=ax^2$ và phương trình bậc hai một ẩn [SĐS]

- `31_01_Ham_So_Y_Bang_Ax_Binh`: đồ thị parabola, tính chất.
- `31_02_Phuong_Trinh_Bac_Hai_Mot_An`: công thức nghiệm, biệt thức, công thức nghiệm thu gọn.
- `31_03_Dinh_Li_Viete`: tổng và tích nghiệm, nhẩm nghiệm, tìm hai số.
- `31_04_Giai_Bai_Toan_Bang_Cach_Lap_Phuong_Trinh_Bac_Hai`: bài toán diện tích, chuyển động, năng suất.

#### Chương 32. Hình trụ, hình nón, hình cầu [HHĐL]

- `32_01_Hinh_Tru`: diện tích xung quanh, thể tích.
- `32_02_Hinh_Non`: diện tích xung quanh, thể tích.
- `32_03_Hinh_Cau`: diện tích mặt cầu, thể tích. → ME (Archimedes và hình cầu nội tiếp hình trụ).

#### Chương 33. Thống kê và xác suất [TKXS]

- `33_01_Bang_Tan_So_Va_Tan_So_Tuong_Doi`: bảng và biểu đồ tần số, tần số tương đối.
- `33_02_Mau_So_Lieu_Ghep_Nhom`: bảng tần số ghép nhóm, biểu đồ tần số ghép nhóm.
- `33_03_Phep_Thu_Ngau_Nhien_Va_Khong_Gian_Mau`: phép thử, không gian mẫu.
- `33_04_Xac_Suat_Cua_Bien_Co`: xác suất trong mô hình đồng khả năng. → XSTK.

**Reel lớp 9:**
1. `two-lines-meet`: hai đường thẳng cắt nhau, song song, trùng nhau; nghiệm của hệ là giao điểm phát sáng.
2. `trig-ratios-shadow`: tam giác vuông co giãn với góc cố định, các tỉ số giữ nguyên; đo chiều cao cột cờ.
3. `inscribed-angle`: điểm chạy trên cung, góc nội tiếp luôn bằng nửa góc ở tâm.
4. `parabola-roots`: parabola dịch lên xuống, số giao điểm với trục hoành đổi theo dấu của $\Delta$; Viète hiện ra từ hai nghiệm.
5. `cylinder-cone-sphere`: đổ nước từ nón và cầu vào trụ, tỉ lệ thể tích 1 : 2 : 3.

**Minh hoạ lớp 9:** `linear-system-graph` (hai đường thẳng, giao điểm), `sqrt-simplify` (từng bước đưa thừa số ra khỏi căn), `right-triangle-trig` (kéo góc, xem sin, cos, tan), `circle-chords-tangents`, `inscribed-angle` (kéo điểm trên đường tròn), `regular-polygon-rotate`, `parabola-delta` (thanh trượt $a$, $b$, $c$, xem $\Delta$ và nghiệm), `solids-volume` (trụ, nón, cầu), `frequency-table` (nhập dữ liệu, ghép nhóm).

### Lớp 10 (chương 34–42)

#### Chương 34. Mệnh đề và tập hợp [SĐS]

- `34_01_Menh_De`: mệnh đề, phủ định, kéo theo, tương đương; lượng từ $\forall$, $\exists$. → TRR (logic mệnh đề, lượng từ).
- `34_02_Tap_Hop_Va_Cac_Phep_Toan`: tập con, giao, hợp, hiệu, phần bù; biểu đồ Venn; các tập con của $\mathbb R$. → TRR (tập hợp).

#### Chương 35. Bất phương trình và hệ bất phương trình bậc nhất hai ẩn [SĐS]

- `35_01_Bat_Phuong_Trinh_Bac_Nhat_Hai_An`: miền nghiệm là nửa mặt phẳng.
- `35_02_He_Bat_Phuong_Trinh_Va_Ung_Dung`: miền đa giác; tìm giá trị lớn nhất, nhỏ nhất của $F=ax+by$ trên miền (bài toán sản xuất).

#### Chương 36. Hệ thức lượng trong tam giác [HHĐL]

- `36_01_Gia_Tri_Luong_Giac_Goc_0_Den_180`: giá trị lượng giác của góc từ $0^\circ$ đến $180^\circ$.
- `36_02_Dinh_Li_Cosin_Va_Dinh_Li_Sin`: hai định lí, công thức diện tích tam giác.
- `36_03_Giai_Tam_Giac_Va_Ung_Dung`: giải tam giác, đo khoảng cách khi có vật cản.

#### Chương 37. Vectơ [HHĐL]

- `37_01_Cac_Khai_Niem_Mo_Dau`: vectơ, độ dài, cùng phương, bằng nhau.
- `37_02_Tong_Va_Hieu_Hai_Vecto`: quy tắc ba điểm, hình bình hành.
- `37_03_Tich_Cua_Vecto_Voi_Mot_So`: tích với một số, trung điểm, trọng tâm.
- `37_04_Tich_Vo_Huong_Cua_Hai_Vecto`: định nghĩa, tính chất, công của lực. → ĐSTT (vectơ, tích vô hướng).

#### Chương 38. Hàm số bậc hai [SĐS]

- `38_01_Ham_So_Va_Do_Thi`: tập xác định, tập giá trị, đồng biến, nghịch biến.
- `38_02_Ham_So_Bac_Hai_Va_Parabola`: đỉnh, trục đối xứng, vẽ parabola; cổng parabola.
- `38_03_Dau_Cua_Tam_Thuc_Bac_Hai`: định lí về dấu đọc từ đồ thị; bất phương trình bậc hai.
- `38_04_Phuong_Trinh_Quy_Ve_Bac_Hai`: phương trình chứa căn dạng $\sqrt{f(x)}=\sqrt{g(x)}$ và $\sqrt{f(x)}=g(x)$.

#### Chương 39. Phương pháp toạ độ trong mặt phẳng [HHĐL]

- `39_01_Toa_Do_Cua_Vecto`: toạ độ vectơ, biểu thức toạ độ của các phép toán.
- `39_02_Phuong_Trinh_Duong_Thang`: phương trình tổng quát, tham số.
- `39_03_Vi_Tri_Tuong_Doi_Goc_Va_Khoang_Cach`: vị trí tương đối, góc giữa hai đường thẳng, khoảng cách từ điểm đến đường thẳng.
- `39_04_Duong_Tron_Trong_Mat_Phang_Toa_Do`: phương trình đường tròn, tiếp tuyến.
- `39_05_Ba_Duong_Conic`: elip, hyperbola, parabola; phương trình chính tắc, ứng dụng (quỹ đạo, gương parabol).

#### Chương 40. Đại số tổ hợp [SĐS]

- `40_01_Quy_Tac_Cong_Va_Quy_Tac_Nhan`: sơ đồ hình cây.
- `40_02_Hoan_Vi_Chinh_Hop_To_Hop`: công thức và cách phân biệt.
- `40_03_Nhi_Thuc_Newton`: khai triển với số mũ 4, 5; tam giác Pascal. → TRR (tổ hợp, đếm), ME (tam giác Pascal).

#### Chương 41. Thống kê [TKXS]

- `41_01_So_Gan_Dung_Va_Sai_So`: số gần đúng, sai số tuyệt đối, tương đối.
- `41_02_So_Dac_Trung_Xu_The_Trung_Tam`: số trung bình, trung vị, tứ phân vị, mốt.
- `41_03_So_Dac_Trung_Do_Phan_Tan`: khoảng biến thiên, khoảng tứ phân vị, phương sai, độ lệch chuẩn; giá trị bất thường. → XSTK.

#### Chương 42. Xác suất cổ điển [TKXS]

- `42_01_Khong_Gian_Mau_Va_Bien_Co`: biến cố là tập con của không gian mẫu; biến cố đối.
- `42_02_Xac_Suat_Co_Dien`: định nghĩa cổ điển, dùng tổ hợp để đếm. → XSTK.

**Reel lớp 10:**
1. `feasible-region`: các nửa mặt phẳng lần lượt bị tô mờ, còn lại miền đa giác; đường mức $F=ax+by$ trượt tới đỉnh tối ưu.
2. `vector-sum-parallelogram`: mũi tên nối đuôi, quy tắc hình bình hành; lực kéo thuyền từ hai bờ.
3. `parabola-sign`: parabola dịch, co, lật; vùng dưới trục hoành đổi màu để đọc dấu tam thức.
4. `conic-slices`: mặt phẳng cắt mặt nón cho đường tròn, elip, parabola, hyperbola; quỹ đạo vệ tinh (phong cách 3D gradient-mountain).
5. `pascal-triangle`: tam giác Pascal mọc từng hàng, nối với số đường đi trên lưới và khai triển $(a+b)^n$.

**Minh hoạ lớp 10:** `venn-sets`, `half-plane` (kéo đường thẳng, chọn miền nghiệm), `linear-programming` (miền nghiệm và đường mức), `triangle-solver` (định lí cos, sin), `vector-playground` (cộng, nhân số, tích vô hướng), `quadratic-graph` (thanh trượt $a$, $b$, $c$; dùng lại `parabola-delta`), `line-distance`, `conic-explorer` (tiêu điểm, tâm sai), `combinatorics-tree`, `boxplot-builder` (nhập dữ liệu, xem tứ phân vị, độ lệch chuẩn).

### Lớp 11 (chương 43–51)

#### Chương 43. Hàm số lượng giác và phương trình lượng giác [SĐS]

- `43_01_Goc_Luong_Giac`: góc lượng giác, radian, đường tròn lượng giác.
- `43_02_Gia_Tri_Luong_Giac_Cua_Goc_Luong_Giac`: định nghĩa trên đường tròn đơn vị, hệ thức cơ bản.
- `43_03_Cong_Thuc_Luong_Giac`: công thức cộng, nhân đôi, biến đổi tích thành tổng và ngược lại.
- `43_04_Ham_So_Luong_Giac_Va_Do_Thi`: hàm chẵn, lẻ, tuần hoàn; đồ thị sin, cos, tan.
- `43_05_Phuong_Trinh_Luong_Giac_Co_Ban`: $\sin x=m$, $\cos x=m$, $\tan x=m$; dao động, sóng âm.

#### Chương 44. Dãy số, cấp số cộng và cấp số nhân [SĐS]

- `44_01_Day_So`: dãy số, dãy tăng, giảm, bị chặn; công thức truy hồi. → TRR (hệ thức truy hồi).
- `44_02_Cap_So_Cong`: số hạng tổng quát, tổng $n$ số hạng đầu.
- `44_03_Cap_So_Nhan`: số hạng tổng quát, tổng $n$ số hạng đầu; lãi kép, phân rã.

#### Chương 45. Giới hạn và hàm số liên tục [SĐS]

- `45_01_Gioi_Han_Cua_Day_So`: giới hạn hữu hạn, vô cực; cấp số nhân lùi vô hạn (nghịch lí Zeno). → GT.
- `45_02_Gioi_Han_Cua_Ham_So`: giới hạn tại một điểm, một phía, ở vô cực. → GT.
- `45_03_Ham_So_Lien_Tuc`: liên tục tại điểm, trên khoảng; dùng để chứng minh phương trình có nghiệm. → GT.

#### Chương 46. Hàm số mũ và hàm số logarit [SĐS]

- `46_01_Luy_Thua_Voi_So_Mu_Thuc`: số mũ nguyên, hữu tỉ, thực.
- `46_02_Logarit`: định nghĩa, tính chất, logarit thập phân, tự nhiên.
- `46_03_Ham_So_Mu_Va_Ham_So_Logarit`: đồ thị, tính chất; mô hình tăng trưởng dân số, độ pH, độ Richter.
- `46_04_Phuong_Trinh_Va_Bat_Phuong_Trinh_Mu_Logarit`: dạng cơ bản.

#### Chương 47. Đạo hàm [SĐS]

- `47_01_Dinh_Nghia_Va_Y_Nghia_Dao_Ham`: vận tốc tức thời, hệ số góc tiếp tuyến; phương trình tiếp tuyến. → GT.
- `47_02_Quy_Tac_Tinh_Dao_Ham`: đạo hàm các hàm sơ cấp, tổng, tích, thương, hàm hợp.
- `47_03_Dao_Ham_Cap_Hai`: đạo hàm cấp hai, gia tốc.

#### Chương 48. Quan hệ song song trong không gian [HHĐL]

- `48_01_Diem_Duong_Thang_Mat_Phang_Trong_Khong_Gian`: các tiên đề, cách xác định mặt phẳng, hình chóp, tứ diện; giao tuyến, giao điểm.
- `48_02_Hai_Duong_Thang_Song_Song`: vị trí tương đối, tính chất.
- `48_03_Duong_Thang_Song_Song_Mat_Phang`: điều kiện, tính chất.
- `48_04_Hai_Mat_Phang_Song_Song`: định lí Thalès trong không gian; hình lăng trụ, hình hộp.
- `48_05_Phep_Chieu_Song_Song`: hình biểu diễn của hình không gian.

#### Chương 49. Quan hệ vuông góc trong không gian [HHĐL]

- `49_01_Goc_Giua_Hai_Duong_Thang`: góc, hai đường thẳng vuông góc.
- `49_02_Duong_Thang_Vuong_Goc_Mat_Phang`: điều kiện, định lí ba đường vuông góc, phép chiếu vuông góc.
- `49_03_Hai_Mat_Phang_Vuong_Goc`: góc nhị diện, điều kiện vuông góc; hình lăng trụ đứng, chóp đều, chóp cụt đều.
- `49_04_Khoang_Cach_Trong_Khong_Gian`: khoảng cách từ điểm đến mặt phẳng, giữa hai đường thẳng chéo nhau.
- `49_05_Goc_Giua_Duong_Thang_Va_Mat_Phang`: góc, góc nhị diện trong bài toán thực tế.
- `49_06_The_Tich`: thể tích khối chóp, lăng trụ, hộp, chóp cụt đều.

#### Chương 50. Mẫu số liệu ghép nhóm [TKXS]

- `50_01_Mau_So_Lieu_Ghep_Nhom`: lập bảng ghép nhóm từ dữ liệu thô.
- `50_02_So_Dac_Trung_Xu_The_Trung_Tam_Ghep_Nhom`: số trung bình, trung vị, tứ phân vị, mốt của mẫu ghép nhóm.

#### Chương 51. Các quy tắc tính xác suất [TKXS]

- `51_01_Bien_Co_Hop_Giao_Doc_Lap`: biến cố hợp, giao, xung khắc, độc lập.
- `51_02_Cong_Thuc_Cong_Va_Nhan_Xac_Suat`: công thức cộng, công thức nhân cho biến cố độc lập; sơ đồ hình cây. → XSTK.

**Reel lớp 11:**
1. `unit-circle-waves`: điểm chạy trên đường tròn đơn vị kéo ra hai sóng sin, cos; đổi biên độ, tần số, pha.
2. `zeno-geometric-series`: hình vuông chia đôi mãi, tổng $\tfrac12+\tfrac14+\dots$ tiến về 1; lãi kép tăng như cấp số nhân.
3. `exponential-vs-log`: hai đồ thị đối xứng qua $y=x$; vi khuẩn nhân đôi, thang Richter.
4. `secant-to-tangent`: cát tuyến quay dần thành tiếp tuyến khi $h\to0$; đồng hồ tốc độ hiện vận tốc tức thời (dùng chung ý tưởng với khoá Giải tích).
5. `perpendicular-in-space`: hình chóp quay trong không gian, mặt phẳng chiếu và khoảng cách sáng lên; góc nhị diện mở ra như cuốn sách (phong cách 3D gradient-mountain).

**Minh hoạ lớp 11:** `unit-circle` (kéo góc, đọc sin, cos, tan), `sinusoid-sliders` ($A\sin(\omega x+\varphi)+B$), `sequence-plot` (cấp số cộng, nhân, truy hồi), `limit-zoom` (phóng to quanh điểm, bảng giá trị hai phía), `exp-log-mirror`, `secant-tangent` (kéo $h$ về 0), `space-geometry-3d` (xoay hình chóp, lăng trụ, bật tắt giao tuyến), `distance-3d`, `grouped-data` (ghép nhóm và tính trung vị), `probability-tree`.

### Lớp 12 (chương 52–57)

#### Chương 52. Ứng dụng đạo hàm để khảo sát và vẽ đồ thị hàm số [SĐS]

- `52_01_Tinh_Don_Dieu_Va_Cuc_Tri`: dấu đạo hàm và chiều biến thiên; cực đại, cực tiểu.
- `52_02_Gia_Tri_Lon_Nhat_Nho_Nhat`: trên đoạn, trên khoảng.
- `52_03_Duong_Tiem_Can`: tiệm cận đứng, ngang, xiên.
- `52_04_Khao_Sat_Va_Ve_Do_Thi`: hàm bậc ba, phân thức bậc nhất trên bậc nhất, bậc hai trên bậc nhất.
- `52_05_Ung_Dung_Dao_Ham_Trong_Thuc_Tien`: bài toán tối ưu (hộp có thể tích lớn nhất, chi phí nhỏ nhất). → GT (ứng dụng đạo hàm), khoá Tối ưu.

#### Chương 53. Nguyên hàm và tích phân [SĐS]

- `53_01_Nguyen_Ham`: định nghĩa, bảng nguyên hàm, tính chất.
- `53_02_Tich_Phan`: diện tích hình thang cong, định nghĩa, công thức Newton–Leibniz. → GT (tích phân xác định).
- `53_03_Ung_Dung_Hinh_Hoc_Cua_Tich_Phan`: diện tích hình phẳng, thể tích vật thể, khối tròn xoay.

#### Chương 54. Vectơ và hệ trục toạ độ trong không gian [HHĐL]

- `54_01_Vecto_Trong_Khong_Gian`: các phép toán, tích vô hướng.
- `54_02_He_Truc_Toa_Do_Trong_Khong_Gian`: toạ độ điểm, vectơ.
- `54_03_Bieu_Thuc_Toa_Do_Cac_Phep_Toan`: biểu thức toạ độ, ứng dụng (vị trí máy bay, drone). → ĐSTT (không gian $\mathbb R^3$).

#### Chương 55. Phương pháp toạ độ trong không gian [HHĐL]

- `55_01_Phuong_Trinh_Mat_Phang`: vectơ pháp tuyến, phương trình tổng quát; khoảng cách từ điểm đến mặt phẳng.
- `55_02_Phuong_Trinh_Duong_Thang`: phương trình tham số, chính tắc; vị trí tương đối.
- `55_03_Cong_Thuc_Tinh_Goc`: góc giữa hai đường thẳng, đường thẳng và mặt phẳng, hai mặt phẳng.
- `55_04_Phuong_Trinh_Mat_Cau`: phương trình mặt cầu, ứng dụng (vùng phủ sóng). → ĐSTT.

#### Chương 56. Số đặc trưng đo mức độ phân tán của mẫu số liệu ghép nhóm [TKXS]

- `56_01_Khoang_Bien_Thien_Va_Khoang_Tu_Phan_Vi`: tính và ý nghĩa.
- `56_02_Phuong_Sai_Va_Do_Lech_Chuan`: tính cho mẫu ghép nhóm, so sánh độ rủi ro hai khoản đầu tư. → XSTK.

#### Chương 57. Xác suất có điều kiện [TKXS]

- `57_01_Xac_Suat_Co_Dieu_Kien`: định nghĩa, bảng $2\times2$, sơ đồ hình cây.
- `57_02_Xac_Suat_Toan_Phan_Va_Cong_Thuc_Bayes`: công thức xác suất toàn phần, Bayes; xét nghiệm y tế. → XSTK, khoá Thống kê Bayes.

**Reel lớp 12:**
1. `derivative-sign-graph`: đồ thị $f'$ đổi dấu đồng bộ với $f$ lên dốc, xuống dốc; cực trị bừng sáng khi $f'=0$.
2. `optimal-box`: tấm bìa cắt góc gấp thành hộp, thể tích hiện trên đồ thị theo độ cắt, điểm cao nhất là nghiệm của $V'=0$.
3. `riemann-to-integral`: các cột chữ nhật mảnh dần lấp đầy diện tích dưới đường cong; vật thể tròn xoay quay quanh trục (3D gradient-mountain).
4. `planes-and-lines-3d`: mặt phẳng, đường thẳng, mặt cầu trong hệ trục $Oxyz$, camera quay chậm.
5. `bayes-medical-test`: 10 000 chấm người, lọc theo xét nghiệm dương tính, tỉ lệ thật sự mắc bệnh nhỏ bất ngờ.

**Minh hoạ lớp 12:** `function-analyzer` (nhập hàm, xem $f$, $f'$, cực trị, tiệm cận), `box-optimizer`, `riemann-sums` (chọn số cột, trái/phải/giữa), `area-between-curves`, `solid-of-revolution` (3D), `coordinate-3d` (điểm, vectơ, mặt phẳng, đường thẳng trong $Oxyz$), `variance-compare` (hai mẫu ghép nhóm), `bayes-tree` (thanh trượt độ nhạy, độ đặc hiệu, tỉ lệ mắc bệnh).

---

## 7. Liên kết sang các khoá khác

| Khoá | Chương ở math-junior dẫn sang |
|---|---|
| Giải tích (`calculus-self-learning`) | 19 (hệ số góc), 45 (giới hạn, liên tục), 47 (đạo hàm), 52 (ứng dụng đạo hàm), 53 (tích phân). Bài cuối mỗi chương này có mục "Học sâu hơn" trỏ sang chương tương ứng. |
| Đại số tuyến tính (`linear-algebra-self-learning`) | 25 (hệ phương trình), 37 và 39 (vectơ, toạ độ phẳng), 54–55 (vectơ và toạ độ không gian). Có thể trỏ thêm bài số phức như phép biến đổi (đang lên kế hoạch ở khoá đó) từ 43 (đường tròn lượng giác). |
| Xác suất và thống kê (`probability-and-statistics-self-learning`) | 07, 15, 24, 33 (xác suất thực nghiệm, lí thuyết), 41, 50, 56 (số đặc trưng), 42, 51, 57 (xác suất cổ điển, quy tắc, có điều kiện, Bayes). |
| Toán rời rạc (`discrete-mathematics-for-computer-science-iuh`) | 01 (chia hết, Euclid), 12 (chứng minh), 34 (mệnh đề, tập hợp), 40 (tổ hợp), 44 (truy hồi). |
| Math Enthusiast (`math-enthusiast`) | 01 (số nguyên tố, Goldbach), 09 ($\sqrt2$ vô tỉ), 22 (chứng minh Pythagore), 32 (Archimedes), 40 (tam giác Pascal). |
| Tối ưu, Thống kê Bayes | 35 (quy hoạch tuyến tính hai biến), 52_05 (bài toán tối ưu), 57_02 (Bayes). |

Chỉ chèn liên kết tới bài đã có thật ở khoá đích; khi viết bài thì tra đường dẫn cụ thể, không đoán.

## 8. Minh hoạ dùng chung

Một số Minh hoạ được dùng nhiều lớp, nên xây một lần với tham số:

| Minh hoạ | Dùng ở |
|---|---|
| `number-line` | 02, 03, 08, 09, 26 |
| `coordinate-plane` (nền cho đồ thị) | 19, 25, 31, 35, 38, 39, 52 |
| `coin-dice-sim` | 07, 15, 24, 33, 42, 51 |
| `bar-chart-builder` / `frequency-table` | 07, 15, 24, 33, 41, 50, 56 |
| `quadratic-graph` / `parabola-delta` | 31, 38 |
| `space-geometry-3d` / `coordinate-3d` | 14, 23, 32, 48, 49, 54, 55 |

Có thể xem trước `~/teaching/interactive_math` để dùng lại Minh hoạ đã có (trục số, đồ thị hàm, đường tròn lượng giác), nhớ bỏ các loader bên thứ ba không cần thiết.

## 9. Thứ tự triển khai đề xuất

1. **Đợt 0: thử khung (3 bài).** Làm trọn `03_03_Phep_Tinh_Voi_Phan_So` (lớp 6), `22_03_Dinh_Li_Pythagore` (lớp 8), `38_02_Ham_So_Bac_Hai_Va_Parabola` (lớp 10), mỗi bài có Minh hoạ và một reel. Dùng ba bài này để chốt giọng văn theo từng lứa tuổi, khung bài, cách nhúng Minh hoạ và các Minh hoạ dùng chung (`number-line`, `coordinate-plane`). Điền `_config.yml` và `_data/course_parts.yml` ở đợt này.
2. **Đợt 1: Lớp 6 (30 bài)**, rồi **Lớp 7 (35 bài)**. Nền tảng số học và hình học cơ bản; xây các Minh hoạ dùng chung sớm.
3. **Đợt 2: Lớp 8 và Lớp 9 (64 bài).** Lớp 9 có kì thi vào lớp 10 nên làm xong trước kì thi là tốt nhất.
4. **Đợt 3: Lớp 10 (28 bài).**
5. **Đợt 4: Lớp 11 (33 bài).** Nhiều hình không gian, cần các Minh hoạ 3D.
6. **Đợt 5: Lớp 12 (19 bài).** Gắn chặt với khoá Giải tích và Xác suất.
7. **Song song:** reel làm bản không tiếng trước và đẩy ngay khi xong từng reel; lồng tiếng Việt sau (ElevenLabs, rồi Gemini TTS).

Phương án khác: ưu tiên hai lớp thi (Lớp 9 và Lớp 12) ngay sau đợt 0, rồi mới quay lại lớp 6–8, 10–11.

Quy tắc chung: mỗi đợt kết thúc bằng một lần `bundle exec jekyll build` sạch, chạy kiểm tra LaTeX (skill `course-latex-check`) và xem lại khung hình các reel.

## 10. Việc còn mở (cần quyết định)

- **Phạm vi nâng cao:** có thêm mục chuyên đề học tập lớp 10–12 của GDPT 2018 (hệ phương trình ba ẩn, quy nạp toán học, phép biến hình, lí thuyết đồ thị, biến ngẫu nhiên rời rạc, toán tài chính, quy hoạch tuyến tính) và bài nâng cao/học sinh giỏi không? Nếu có, đề xuất đặt thành bài cuối mỗi chương hoặc một phần riêng "Chuyên đề".
- **Bản tiếng Anh:** template hỗ trợ hai ngôn ngữ. Vì bám chương trình Việt Nam, đề xuất chỉ làm tiếng Việt trước (như khoá Piano); tắt nút chuyển ngôn ngữ cho tới khi có quyết định.
- **Ôn thi:** có thêm đề ôn tập cuối mỗi lớp (thi vào 10, thi tốt nghiệp THPT) theo định dạng mới (trắc nghiệm nhiều lựa chọn, đúng/sai, trả lời ngắn) không?
- **Thứ tự triển khai:** theo lớp 6 → 12, hay ưu tiên lớp 9 và 12 trước.
- **Chương 00:** viết lại thành "Hướng dẫn học khoá này" hay xoá.
- **Số reel:** 5 reel mỗi lớp (35 reel) là mức đề xuất; có thể tăng cho các chủ đề nhiều hình (hình học không gian, lượng giác).
- **Tên khoá hiển thị** trong `_config.yml` (ví dụ "Toán phổ thông 6–12") và tên miền Cloudflare Pages.
