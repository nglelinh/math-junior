---
layout: post
title: "Khoảng biến thiên và khoảng tứ phân vị của mẫu ghép nhóm"
chapter: '56'
order: 1
lang: vi
categories:
- chapter56
lesson_type: required
excerpt: "Cách tính khoảng biến thiên R và khoảng tứ phân vị Δ_Q của mẫu số liệu ghép nhóm để đo mức độ phân tán và nhận diện giá trị ngoại lệ."
---

Hai lớp học có cùng điểm trung bình là $7{,}5$, nhưng một lớp có điểm trải đều từ $2$ đến $10$, còn lớp kia tập trung chặt từ $6{,}5$ đến $8{,}5$. Để đo độ trải rộng hay mức độ phân tán của dữ liệu đã được gom thành các nhóm $[a_i; a_{i+1})$, ta dùng **khoảng biến thiên** và **khoảng tứ phân vị** của mẫu số liệu ghép nhóm.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- tính **khoảng biến thiên** $R$ của mẫu số liệu ghép nhóm (chú ý loại bỏ nhóm có tần số bằng $0$ ở hai đầu);
- xác định các tứ phân vị $Q_1, Q_3$ và tính **khoảng tứ phân vị** $\Delta_Q = Q_3 - Q_1$;
- giải thích ý nghĩa thực tiễn của $R$ và $\Delta_Q$, đặc biệt là tính bền vững của $\Delta_Q$ trước giá trị ngoại lệ.

</div>

## Bài toán mở đầu

Một công ty thống kê mức lương hằng tháng (triệu đồng) của $80$ nhân viên: có $79$ nhân viên nhận lương từ $6$ đến $16$ triệu đồng, nhưng riêng một giám đốc điều hành nhận mức lương $95$ triệu đồng (làm xuất hiện nhóm $[90; 100)$ ở cuối bảng).

**Câu hỏi:** Nếu dùng **khoảng biến thiên** $R = 100 - 6 = 94$ (triệu đồng) để mô tả độ chênh lệch thu nhập của nhân viên trong công ty, con số $94$ có phản ánh trung thực mức độ phân tán của đa số nhân viên không? Làm sao loại bỏ ảnh hưởng của những giá trị quá cá biệt ở hai đầu?

## Trực giác và Khám phá

Để đo độ phân tán của một mẫu số liệu ghép nhóm, ta có hai công cụ bổ sung cho nhau:

1. **Khoảng biến thiên $R$ ("cái thước đo toàn phần"):** Chỉ lấy đầu mút phải của nhóm cuối cùng (có tần số $> 0$) trừ đi đầu mút trái của nhóm đầu tiên (có tần số $> 0$).
   - Ưu điểm: tính trong $1$ giây, cho biết phạm vi tổng thể mà dữ liệu trải ra.
   - Nhược điểm: chỉ nhìn vào đúng hai đầu mút ngoài cùng, nên chỉ cần **một giá trị ngoại lệ** (như mức lương $95$ triệu ở bài toán mở đầu) là $R$ bị kéo giãn phồng to ngay lập tức!
2. **Khoảng tứ phân vị $\Delta_Q = Q_3 - Q_1$ ("cái thước đo lõi $50\%$ ở giữa"):**
   - Tứ phân vị thứ nhất $Q_1$ đánh dấu mốc $25\%$ số liệu thấp nhất; tứ phân vị thứ ba $Q_3$ đánh dấu mốc $75\%$ (tức bỏ lại $25\%$ số liệu cao nhất phía trên).
   - Khi lấy hiệu $\Delta_Q = Q_3 - Q_1$, ta đo đúng bề rộng của **$50\%$ số liệu nằm ở chính giữa**. Nhờ cắt bỏ $25\%$ ở hai đầu, $\Delta_Q$ **bền vững (không bị nhiễu)** trước các giá trị ngoại lệ!

<div class="content-box insight-box textbook-block" markdown="1">
**Cách hiểu công thức nội suy tuyến tính $Q_r$:**
Trong công thức $Q_r = u_m + \dfrac{\frac{rn}{4} - C}{n_m}\cdot (u_{m+1} - u_m)$, ta giả sử $n_m$ phần tử trong nhóm $[u_m; u_{m+1})$ phân bố **đều** trên đoạn có độ dài $(u_{m+1} - u_m)$. Ta đã có $C$ phần tử ở các nhóm trước, cần lấy thêm $\left(\dfrac{rn}{4} - C\right)$ phần tử trong tổng số $n_m$ phần tử của nhóm này, nên vị trí $Q_r$ tiến thêm đúng tỉ lệ đó vào bên trong khoảng $[u_m; u_{m+1})$.
</div>

<div class="reel-video-card" style="max-width:420px;margin:1.25rem auto;">
  <video controls playsinline preload="metadata" style="width:100%;border-radius:14px;background:#060914;box-shadow:0 10px 30px rgba(0,0,0,0.35);">
    <source src="{{ site.baseurl }}/public/videos/reels/mj-5601-range-iqr.mp4" type="video/mp4">
    <track kind="subtitles" srclang="vi" label="Tiếng Việt" src="{{ site.baseurl }}/public/videos/reels/mj-5601-range-iqr.vtt">
  </video>
</div>

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Khoảng biến thiên).** Xét mẫu số liệu ghép nhóm gồm $k$ nhóm liên tiếp có tần số **khác $0$**: $[a_1; a_2), [a_2; a_3), \dots, [a_k; a_{k+1})$ (nếu hai đầu bảng có nhóm tần số bằng $0$ thì bỏ qua). **Khoảng biến thiên** của mẫu số liệu ghép nhóm đó là:

$$R = a_{k+1} - a_1.$$

</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Tứ phân vị và khoảng tứ phân vị của mẫu ghép nhóm).** Với cỡ mẫu $n = n_1 + n_2 + \dots + n_k$, tứ phân vị thứ $r$ ($r \in \{1; 2; 3\}$) thuộc nhóm $[u_m; u_{m+1})$ đầu tiên có tần số tích luỹ $cf_m \ge \dfrac{rn}{4}$, và được tính bởi:

$$Q_r = u_m + \dfrac{\dfrac{rn}{4} - C}{n_m}\cdot (u_{m+1} - u_m),$$

trong đó $C = cf_{m-1}$ là tần số tích luỹ của nhóm đứng ngay trước nhóm chứa $Q_r$ (quy ước $C = 0$ nếu $m = 1$) và $n_m$ là tần số của nhóm chứa $Q_r$.

**Khoảng tứ phân vị** là:

$$\Delta_Q = Q_3 - Q_1.$$

</div>

<div class="textbook-statement" markdown="1">
**Quy tắc nhận diện giá trị ngoại lệ (tham khảo ứng dụng thực tế):** Giá trị $x$ trong mẫu thường được xem là **giá trị ngoại lệ** (bất thường) nếu:

$$x < Q_1 - 1{,}5\Delta_Q \quad \text{hoặc} \quad x > Q_3 + 1{,}5\Delta_Q.$$

</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi thường gặp cần tránh:**
1. **Không loại bỏ nhóm có tần số bằng $0$ ở hai đầu khi tính $R$:** Nếu bảng có nhóm đầu $[0; 5)$ nhưng tần số $n_1 = 0$, thì đầu mút trái thực sự là đầu mút của nhóm đầu tiên có $n_i > 0$ (ví dụ $5$, không phải $0$!).
2. **Dùng nhầm $cf_m$ thay cho $C = cf_{m-1}$:** Trong tử số $\dfrac{rn}{4} - C$, $C$ là tần số tích luỹ của **nhóm ngay trước đó**, nhờ vậy $\dfrac{rn}{4} - C$ luôn $\ge 0$. Nếu lấy nhầm $cf_m$ thì hiệu sẽ bị âm!
3. **Quên nhân với độ dài nhóm $(u_{m+1} - u_m)$:** Khi độ dài nhóm khác $1$ (ví dụ $5$ hoặc $10$), quên nhân $(u_{m+1} - u_m)$ làm kết quả $Q_r$ sai hoàn toàn.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính $R$ và $\Delta_Q$ đầy đủ các bước).** Thời gian chờ khám bệnh (đơn vị: phút) của $40$ bệnh nhân tại một phòng khám được thống kê như sau:

| Thời gian (phút) | $[0; 5)$ | $[5; 10)$ | $[10; 15)$ | $[15; 20)$ | $[20; 25)$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Số bệnh nhân ($n_i$) | $4$ | $10$ | $14$ | $8$ | $4$ |

Tính khoảng biến thiên $R$ và khoảng tứ phân vị $\Delta_Q$.

**Lời giải.**
- **Khoảng biến thiên:** Nhóm đầu và cuối đều có tần số $> 0$, nên $R = 25 - 0 = 25$ (phút).
- **Lập cột tần số tích luỹ:** $4;\; 14;\; 28;\; 36;\; 40$ (cỡ mẫu $n = 40$).
- **Tìm $Q_1$:** Ta có $\dfrac{n}{4} = \dfrac{40}{4} = 10$. Nhóm đầu tiên có tần số tích luỹ $\ge 10$ là $[5; 10)$ (vì $cf_1 = 4 < 10 \le 14 = cf_2$), với $u_2 = 5$, độ dài nhóm $5$, $n_2 = 10$ và $C = 4$:

  $$Q_1 = 5 + \dfrac{10 - 4}{10}\cdot 5 = 5 + 3 = 8.$$

- **Tìm $Q_3$:** Ta có $\dfrac{3n}{4} = \dfrac{3 \cdot 40}{4} = 30$. Nhóm đầu tiên có tần số tích luỹ $\ge 30$ là $[15; 20)$ (vì $cf_3 = 28 < 30 \le 36 = cf_4$), với $u_4 = 15$, độ dài nhóm $5$, $n_4 = 8$ và $C = 28$:

  $$Q_3 = 15 + \dfrac{30 - 28}{8}\cdot 5 = 15 + 1{,}25 = 16{,}25.$$

- **Khoảng tứ phân vị:** $\Delta_Q = Q_3 - Q_1 = 16{,}25 - 8 = 8{,}25$ (phút).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Phát hiện giá trị ngoại lệ bằng $\Delta_Q$).** Tiếp tục bảng số liệu của **Ví dụ 1** ($Q_1 = 8$, $Q_3 = 16{,}25$, $\Delta_Q = 8{,}25$). Nếu hôm sau có một bệnh nhân phải chờ tới $32$ phút mới tới lượt khám, thời gian $32$ phút này có được coi là giá trị ngoại lệ bất thường không?

**Lời giải.** Tính ngưỡng trên để nhận diện giá trị ngoại lệ:

$$Q_3 + 1{,}5\Delta_Q = 16{,}25 + 1{,}5 \cdot 8{,}25 = 16{,}25 + 12{,}375 = 28{,}625\text{ (phút)}.$$

Vì $32 > 28{,}625$ nên thời gian chờ $32$ phút **là giá trị ngoại lệ** (phòng khám cần kiểm tra xem có sự cố đột xuất nào không).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Phân tích thu nhập với bảng có tần số lớn).** Khảo sát mức lương (triệu đồng) của $80$ nhân viên văn phòng tại một doanh nghiệp:

| Mức lương (triệu đồng) | $[6; 8)$ | $[8; 10)$ | $[10; 12)$ | $[12; 14)$ | $[14; 16)$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Số nhân viên ($n_i$) | $12$ | $20$ | $28$ | $12$ | $8$ |

Tính khoảng biến thiên $R$ và khoảng tứ phân vị $\Delta_Q$.

**Lời giải.**
- Khoảng biến thiên: $R = 16 - 6 = 10$ (triệu đồng).
- Tần số tích luỹ: $12;\; 32;\; 60;\; 72;\; 80$ ($n = 80$).
- $\dfrac{n}{4} = 20 \implies Q_1 \in [8; 10)$ (với $n_2 = 20, C = 12$):

  $$Q_1 = 8 + \dfrac{20 - 12}{20}\cdot 2 = 8 + 0{,}8 = 8{,}8.$$

- $\dfrac{3n}{4} = 60 \implies Q_3 \in [10; 12)$ (vì $cf_3 = 60 \ge 60$, với $n_3 = 28, C = 32$):

  $$Q_3 = 10 + \dfrac{60 - 32}{28}\cdot 2 = 10 + 2 = 12{,}0.$$

- Khoảng tứ phân vị: $\Delta_Q = 12{,}0 - 8{,}8 = 3{,}2$ (triệu đồng).
</div>

## Ứng dụng

Khoảng biến thiên và khoảng tứ phân vị được dùng rộng rãi trong phân tích dữ liệu thực tế:

- **Kiểm soát chất lượng sản xuất:** So sánh $\Delta_Q$ giữa hai dây chuyền đóng gói hoặc hai máy tiện giúp đánh giá dây chuyền nào sản xuất đồng đều hơn mà không bị đánh lừa bởi vài sản phẩm lỗi cá biệt.
- **Khoa học dữ liệu và Làm sạch dữ liệu (Data Cleaning):** Quy tắc $[Q_1 - 1{,}5\Delta_Q;\; Q_3 + 1{,}5\Delta_Q]$ là thuật toán chuẩn trong biểu đồ hộp (Boxplot) để tự động gắn cờ các điểm dữ liệu lỗi nhập liệu hoặc giao dịch gian lận bất thường.
- **Kinh tế và Nhân sự:** Khi báo cáo mức lương hoặc giá nhà đất, giới phân tích ưu tiên dùng trung vị và khoảng tứ phân vị $\Delta_Q$ thay vì giá trị lớn nhất/nhỏ nhất để phản ánh đúng mức sống của số đông.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa khoảng biến thiên và khoảng tứ phân vị mẫu ghép nhóm]({{ site.baseurl }}/public/images/chapter56/ex_56_01_grouped_iqr.svg)

**Bài 1.** Tính khoảng biến thiên $R$ và khoảng tứ phân vị $\Delta_Q$ của mẫu số liệu ghép nhóm sau (thời gian chạy cự li $100\text{ m}$ của $40$ học sinh, tính bằng giây):

| Thời gian (giây) | $[10; 20)$ | $[20; 30)$ | $[30; 40)$ | $[40; 50)$ |
| :--- | :---: | :---: | :---: | :---: |
| Số học sinh | $6$ | $10$ | $16$ | $8$ |

<details markdown="1">
<summary>Đáp án</summary>

- Khoảng biến thiên: $R = 50 - 10 = 40$.
- Tần số tích luỹ: $6;\; 16;\; 32;\; 40$ ($n = 40$).
- $\dfrac{n}{4} = 10 \implies Q_1 \in [20; 30)$: $Q_1 = 20 + \dfrac{10 - 6}{10}\cdot 10 = 24$.
- $\dfrac{3n}{4} = 30 \implies Q_3 \in [30; 40)$: $Q_3 = 30 + \dfrac{30 - 16}{16}\cdot 10 = 30 + 8{,}75 = 38{,}75$.
- $\Delta_Q = 38{,}75 - 24 = 14{,}75$.

</details>

**Bài 2.** Cho bảng phân bố tần số ghép nhóm về chiều cao (cm) của $20$ cây cảnh:

| Chiều cao (cm) | $[40; 50)$ | $[50; 60)$ | $[60; 70)$ | $[70; 80)$ | $[80; 90)$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Số cây | $0$ | $5$ | $9$ | $6$ | $0$ |

Tính khoảng biến thiên $R$ của mẫu số liệu trên.

<details markdown="1">
<summary>Đáp án</summary>

Nhóm đầu tiên có tần số khác $0$ là $[50; 60)$ và nhóm cuối cùng có tần số khác $0$ là $[70; 80)$.
Vậy khoảng biến thiên là $R = 80 - 50 = 30\text{ cm}$ (không phải $90 - 40 = 50$).

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Một mẫu số liệu ghép nhóm có $Q_1 = 14$ và $Q_3 = 22$.
a) Tính khoảng tứ phân vị $\Delta_Q$.
b) Giá trị $x = 36$ có phải là giá trị ngoại lệ của mẫu số liệu này không?

<details markdown="1">
<summary>Đáp án</summary>

a) $\Delta_Q = Q_3 - Q_1 = 22 - 14 = 8$.
b) Ngưỡng trên là $Q_3 + 1{,}5\Delta_Q = 22 + 1{,}5 \cdot 8 = 34$. Vì $36 > 34$ nên $x = 36$ **là giá trị ngoại lệ**.

</details>

**Bài 4.** Nếu cộng thêm cùng một số $c$ vào tất cả các đầu mút của một mẫu số liệu ghép nhóm (ví dụ đổi từ thang điểm $0$–$10$ bằng cách cộng thêm $2$ điểm cho mọi thí sinh), thì khoảng biến thiên $R$ và khoảng tứ phân vị $\Delta_Q$ thay đổi như thế nào?

<details markdown="1">
<summary>Đáp án</summary>

Cả $a_1, a_{k+1}, Q_1, Q_3$ đều tăng thêm $c$, nên hiệu $R = (a_{k+1} + c) - (a_1 + c) = a_{k+1} - a_1$ và $\Delta_Q = (Q_3 + c) - (Q_1 + c) = Q_3 - Q_1$ đều **không thay đổi**! (Dịch chuyển dữ liệu không làm thay đổi độ phân tán.)

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Chứng minh rằng đối với mọi mẫu số liệu ghép nhóm gồm $k$ nhóm liên tiếp có tần số khác $0$, ta luôn có bất đẳng thức:

$$0 \le \Delta_Q \le R.$$

Khi nào dấu bằng $\Delta_Q = 0$ có thể xảy ra?

<details markdown="1">
<summary>Đáp án</summary>

Theo định nghĩa, $a_1 \le Q_1 \le Q_3 \le a_{k+1}$ (vì mọi tứ phân vị đều nằm trong đoạn $[a_1; a_{k+1}]$ và $Q_1 \le Q_3$).
Do đó $0 \le Q_3 - Q_1 \le a_{k+1} - a_1$, tức $0 \le \Delta_Q \le R$.
Dấu bằng $\Delta_Q = 0$ xảy ra khi $Q_1 = Q_3$: điều này chỉ xảy ra nếu cả $Q_1$ và $Q_3$ rơi vào cùng một nhóm $[u_m; u_{m+1})$ và $\dfrac{n}{4} = \dfrac{3n}{4}$ (vô lí với $n > 0$), nên thực tế với mẫu ghép nhóm có $n > 0$ thì $Q_1 < Q_3$ (hay $\Delta_Q > 0$ chặt). *(Với mẫu số liệu không ghép nhóm, $\Delta_Q = 0$ xảy ra khi có ít nhất $50\%$ số liệu ở giữa bằng nhau.)*

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 6.** Hai lớp 12A và 12B cùng thi thử môn Toán. Kết quả phân tích cho thấy:
- Lớp 12A: $R_A = 6{,}0$ điểm, $\Delta_{Q,A} = 1{,}2$ điểm.
- Lớp 12B: $R_B = 5{,}0$ điểm, $\Delta_{Q,B} = 2{,}8$ điểm.
Một bạn nhìn vào $R_A > R_B$ rồi kết luận: *"Điểm số của lớp 12A phân tán hơn lớp 12B."*
Nhận xét đó có thuyết phục không? Hãy giải thích điều gì có thể đang xảy ra ở lớp 12A!

<details markdown="1">
<summary>Đáp án</summary>

**Chưa thuyết phục.** Lớp 12A có khoảng biến thiên $R_A$ lớn hơn chỉ có thể do có $1$ hoặc $2$ học sinh đạt điểm rất thấp hoặc rất cao (giá trị ngoại lệ). Trong khi đó, khoảng tứ phân vị $\Delta_{Q,A} = 1{,}2$ nhỏ hơn rất nhiều so với $\Delta_{Q,B} = 2{,}8$, chứng tỏ **$50\%$ học sinh ở giữa của lớp 12A học đồng đều hơn hẳn lớp 12B**.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 7 (Câu hỏi mở).** Khi thiết kế một bảng thống kê ghép nhóm cho cùng một tập dữ liệu gốc gồm $50$ số đo, nếu ta chia thành $5$ nhóm (mỗi nhóm rộng $10$ đơn vị) so với chia thành $10$ nhóm (mỗi nhóm rộng $5$ đơn vị), khoảng biến thiên $R$ và khoảng tứ phân vị $\Delta_Q$ có thể thay đổi một chút. Theo em, vì sao có sự chênh lệch nhỏ đó, và có nên chia quá ít nhóm (chỉ $2$ nhóm) hoặc quá nhiều nhóm ($25$ nhóm) không?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Một mẫu số liệu ghép nhóm có nhóm đầu tiên (khác $0$) là $[10; 15)$ và nhóm cuối cùng (khác $0$) là $[40; 45)$. Tính khoảng biến thiên $R$.

<details>
<summary>Đáp án</summary>

$R = 45 - 10 = 35$.

</details>

**Bài tập 2 (Thông hiểu).** Chiều cao (cm) của $32$ cây giống được cho ở bảng:

| Chiều cao (cm) | $[10; 20)$ | $[20; 30)$ | $[30; 40)$ | $[40; 50)$ |
| :--- | :---: | :---: | :---: | :---: |
| Số cây | $6$ | $10$ | $12$ | $4$ |

Tìm khoảng tứ phân vị $\Delta_Q$ (làm tròn đến hàng phần trăm).

<details>
<summary>Đáp án</summary>

Tần số tích luỹ: $6, 16, 28, 32$ ($n = 32$).
- $\frac{n}{4} = 8 \implies Q_1 \in [20; 30)$: $Q_1 = 20 + \frac{8 - 6}{10}\cdot 10 = 22$.
- $\frac{3n}{4} = 24 \implies Q_3 \in [30; 40)$: $Q_3 = 30 + \frac{24 - 16}{12}\cdot 10 = 30 + \frac{20}{3} \approx 36{,}67$.
- $\Delta_Q = Q_3 - Q_1 \approx 36{,}67 - 22 = 14{,}67\text{ cm}$.

</details>

**Bài tập 3 (Vận dụng).** Hai máy đóng gói tự động A và B cho bảng phân bố khối lượng (gam) của $40$ gói trà như sau: máy A có $\Delta_Q = 1{,}4\text{ g}$, máy B có $\Delta_Q = 3{,}2\text{ g}$, cùng có trung vị $50{,}0\text{ g}$. Máy nào hoạt động ổn định hơn? Vì sao?

<details>
<summary>Đáp án</summary>

**Máy A** hoạt động ổn định hơn vì khoảng tứ phân vị $\Delta_Q$ của máy A nhỏ hơn ($1{,}4 < 3{,}2$), chứng tỏ $50\%$ số gói ở giữa tập trung sát quanh mức chuẩn $50\text{ g}$ hơn.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Khoảng biến thiên:** $R = a_{k+1} - a_1$ (với các nhóm ở hai đầu có tần số khác $0$).
- **Tứ phân vị:** $Q_r = u_m + \dfrac{\frac{rn}{4} - C}{n_m}(u_{m+1} - u_m)$ ($r \in \{1; 2; 3\}$).
- **Khoảng tứ phân vị:** $\Delta_Q = Q_3 - Q_1$, đo độ phân tán của $50\%$ số liệu ở giữa và không bị ảnh hưởng bởi giá trị ngoại lệ.
</div>
