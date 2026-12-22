---
layout: post
title: "Các số đặc trưng đo xu thế trung tâm của mẫu ghép nhóm"
chapter: '50'
order: 2
lang: vi
categories:
- chapter50
lesson_type: required
excerpt: "Công thức ước lượng số trung bình, trung vị, tứ phân vị và mốt cho bảng tần số ghép nhóm."
---

Khi chỉ có trong tay bảng tần số ghép nhóm (không còn số liệu chi tiết của từng cá nhân), ta vẫn ước lượng được rất chính xác **số trung bình**, **trung vị**, **tứ phân vị** và **mốt** bằng phương pháp nội suy tuyến tính bên trong nhóm chứa chúng!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- tính **số trung bình** $\overline{x} = \dfrac{1}{n}\sum m_i c_i$ của mẫu số liệu ghép nhóm;
- xác định nhóm chứa **trung vị ($M_e$)** và **tứ phân vị ($Q_1, Q_2, Q_3$)** rồi áp dụng công thức nội suy;
- tìm nhóm chứa **mốt** và tính ước lượng **mốt ($M_o$)** của mẫu số liệu ghép nhóm.

</div>

## Bài toán mở đầu

Sau khi tổng hợp thời gian hoàn thành bài kiểm tra (tính bằng phút) của $40$ học sinh thành bảng ghép nhóm gồm $3$ dòng: $[10; 20)$ ($8$ em), $[20; 30)$ ($18$ em), $[30; 40)$ ($14$ em), giáo viên không còn giữ danh sách $40$ con số ban đầu nữa. Nhà trường lại yêu cầu báo cáo thời gian làm bài trung bình, thời gian trung vị và khoảng thời gian phổ biến nhất (mốt) của lớp.

**Câu hỏi:** Chỉ từ $3$ dòng bảng ghép nhóm trên, làm sao ước lượng được giá trị trung vị và mốt nằm ở vị trí cụ thể nào bên trong khoảng $[20; 30)$ chứ không chỉ nói chung chung là "nằm trong $[20; 30)$"?

## Trực giác và Khám phá

Để ước lượng các số đặc trưng từ bảng ghép nhóm, ta dùng ba ý tưởng trực quan rất tự nhiên:

1. **Số trung bình ($\overline{x}$):** Ta thay toàn bộ $m_i$ phần tử trong nhóm $[a_i; a_{i+1})$ bằng chính giá trị đại diện $c_i$ của nhóm đó, rồi tính trung bình cộng có trọng số $\dfrac{\sum m_i c_i}{n}$.
2. **Trung vị ($M_e$) và Tứ phân vị ($Q_p$):** Ta cộng dồn tần số từ trái sang phải (gọi là **tần số tích luỹ**) để xem mốc vị trí $\dfrac{pn}{4}$ (với $p = 1, 2, 3$; riêng trung vị là $p = 2$, mốc $\dfrac{n}{2}$) rơi vào nhóm $[u_m; u_{m+1})$ nào. Giả sử $n_m$ phần tử trong nhóm đó được rải đều trên đoạn từ $u_m$ đến $u_{m+1}$. Trước nhóm này đã có $C$ phần tử, nên ta cần đi thêm $\left(\dfrac{pn}{4} - C\right)$ phần tử nữa bên trong nhóm — tương ứng tỉ lệ $\dfrac{\frac{pn}{4} - C}{n_m}$ của độ dài nhóm $(u_{m+1} - u_m)$!
3. **Mốt ($M_o$):** Nhóm có cột cao nhất (tần số lớn nhất $n_m$) gọi là **nhóm chứa mốt**. Nếu hai nhóm kề bên có chiều cao bằng nhau ($n_{m-1} = n_{m+1}$) thì đỉnh mốt nằm đúng chính giữa $[u_m; u_{m+1})$. Nếu nhóm bên phải cao hơn nhóm bên trái ($n_{m+1} > n_{m-1}$), đỉnh mốt bị "kéo" lệch sang phải — công thức mốt chia độ dài nhóm theo đúng tỉ lệ chênh lệch $(n_m - n_{m-1})$ và $(n_m - n_{m+1})$.

Hãy điều chỉnh tần số các nhóm trong minh hoạ dưới đây để quan sát vạch số trung bình $\overline{x}$ và nhóm mốt thay đổi trực tiếp trên biểu đồ:

{% include interactive-frame.html path="interactives/chapter50/grouped-histogram.html" title="Minh hoạ: Biểu đồ tần số ghép nhóm & Số trung bình" description="Điều chỉnh tần số các nhóm để thấy vạch số trung bình x̄ và nhóm mốt thay đổi trực tiếp." height="450px" %}

## Định nghĩa và Kết quả chính

Cho mẫu số liệu ghép nhóm có cỡ mẫu $n = m_1 + m_2 + \ldots + m_k$, nhóm thứ $i$ là $[a_i; a_{i+1})$ với giá trị đại diện $c_i = \dfrac{a_i + a_{i+1}}{2}$ và tần số $m_i$:

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Các số đặc trưng xu thế trung tâm của mẫu ghép nhóm).**
1. **Số trung bình:**

$$\overline{x} = \dfrac{m_1 c_1 + m_2 c_2 + \ldots + m_k c_k}{n}.$$

2. **Tứ phân vị $Q_p$ ($p = 1, 2, 3$) và Trung vị ($M_e = Q_2$):**
   Gọi $[u_m; u_{m+1})$ là nhóm **đầu tiên** có tần số tích luỹ lớn hơn hoặc bằng $\dfrac{pn}{4}$. Gọi $C$ là tổng tần số các nhóm đứng **trước** nhóm $[u_m; u_{m+1})$ và $n_m$ là tần số của chính nhóm đó. Khi đó:

$$Q_p = u_m + \dfrac{\frac{pn}{4} - C}{n_m} \cdot (u_{m+1} - u_m).$$

3. **Mốt ($M_o$):** Gọi $[u_m; u_{m+1})$ là nhóm có tần số **lớn nhất** ($n_m$). Gọi $n_{m-1}$ và $n_{m+1}$ lần lượt là tần số của nhóm đứng ngay trước và ngay sau nhóm đó:

$$M_o = u_m + \dfrac{n_m - n_{m-1}}{(n_m - n_{m-1}) + (n_m - n_{m+1})} \cdot (u_{m+1} - u_m).$$
</div>

<div class="textbook-statement" markdown="1">
**Trường hợp biên khi tính Mốt.**
- Nếu nhóm chứa mốt là **nhóm đầu tiên** ($m = 1$) thì ta quy ước $n_{m-1} = 0$.
- Nếu nhóm chứa mốt là **nhóm cuối cùng** ($m = k$) thì ta quy ước $n_{m+1} = 0$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
- **Thay nhầm $C$ khi tính $Q_p$:** $C$ là tần số tích luỹ của nhóm đứng **trước** nhóm chứa $Q_p$ (tức là luôn có $C < \dfrac{pn}{4}$), không phải tần số tích luỹ của chính nhóm chứa $Q_p$.
- **Quên hiệu chỉnh biên trước khi áp dụng công thức:** Nếu bảng gốc là các khoảng số nguyên rời rạc (`1–5`, `6–10`...), bắt buộc phải hiệu chỉnh thành $[0{,}5; 5{,}5)$, $[5{,}5; 10{,}5)$... rồi mới lấy $u_m$ và độ dài $(u_{m+1} - u_m)$ thay vào công thức $Q_p$ và $M_o$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính số trung bình và trung vị).** Cho bảng thời gian (phút) hoàn thành bài kiểm tra của $40$ học sinh:
$[10; 20)$ ($8$ em); $[20; 30)$ ($18$ em); $[30; 40)$ ($14$ em).
Tính số trung bình $\overline{x}$ và trung vị $M_e$.

**Lời giải.**
- Giá trị đại diện lần lượt là $15, 25, 35$. Số trung bình là:

$$\overline{x} = \dfrac{8 \cdot 15 + 18 \cdot 25 + 14 \cdot 35}{40} = \dfrac{120 + 450 + 490}{40} = \dfrac{1\,060}{40} = 26{,}5\text{ phút}.$$

- Tìm $M_e$: vị trí $\dfrac{n}{2} = \dfrac{40}{2} = 20$. Nhóm $1$ có tần số tích luỹ $8 < 20$; cộng thêm nhóm $2$ được $8 + 18 = 26 \ge 20$. Vậy nhóm chứa $M_e$ là $[20; 30)$ với $u_m = 20$, $C = 8$, $n_m = 18$, $u_{m+1} - u_m = 10$:

$$M_e = 20 + \dfrac{20 - 8}{18} \cdot 10 = 20 + \dfrac{120}{18} \approx 26{,}67\text{ phút}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính trọn bộ tứ phân vị $Q_1, Q_2, Q_3$ và mốt $M_o$).** Chiều cao ($\text{cm}$) của $60$ học sinh được thống kê như sau:

| Chiều cao ($\text{cm}$) | $[150; 155)$ | $[155; 160)$ | $[160; 165)$ | $[165; 170)$ | $[170; 175)$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Số học sinh ($m_i$) | $6$ | $14$ | $22$ | $12$ | $6$ |
| Tần số tích luỹ | $6$ | $20$ | $42$ | $54$ | $60$ |

Tính $Q_1, Q_2, Q_3$ và $M_o$ (làm tròn đến $2$ chữ số thập phân).

**Lời giải.**
Độ dài mỗi nhóm đều là $5\text{ cm}$.
- Tìm $Q_1$ (mốc $\dfrac{n}{4} = 15$): Nhóm chứa $Q_1$ là $[155; 160)$ ($C = 6, n_m = 14$):

$$Q_1 = 155 + \dfrac{15 - 6}{14} \cdot 5 = 155 + \dfrac{45}{14} \approx 158{,}21\text{ cm}.$$

- Tìm $Q_2$ (mốc $\dfrac{2n}{4} = 30$): Nhóm chứa $Q_2$ là $[160; 165)$ ($C = 20, n_m = 22$):

$$Q_2 = 160 + \dfrac{30 - 20}{22} \cdot 5 = 160 + \dfrac{50}{22} \approx 162{,}27\text{ cm}.$$

- Tìm $Q_3$ (mốc $\dfrac{3n}{4} = 45$): Nhóm chứa $Q_3$ là $[165; 170)$ ($C = 42, n_m = 12$):

$$Q_3 = 165 + \dfrac{45 - 42}{12} \cdot 5 = 165 + \dfrac{15}{12} = 166{,}25\text{ cm}.$$

- Tìm $M_o$: Nhóm có tần số lớn nhất là $[160; 165)$ ($n_m = 22, n_{m-1} = 14, n_{m+1} = 12$):

$$M_o = 160 + \dfrac{22 - 14}{(22 - 14) + (22 - 12)} \cdot 5 = 160 + \dfrac{8}{8 + 10} \cdot 5 = 160 + \dfrac{40}{18} \approx 162{,}22\text{ cm}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Nhóm chứa mốt là nhóm đầu tiên).** Thời lượng các cuộc gọi (phút) tới tổng đài hỗ trợ trong một ngày được ghi nhận: $[0; 2)$ ($20$ cuộc), $[2; 4)$ ($12$ cuộc), $[4; 6)$ ($8$ cuộc). Tính mốt $M_o$.

**Lời giải.**
Nhóm có tần số lớn nhất là nhóm đầu tiên $[0; 2)$ với $n_m = 20$. Ta lấy $n_{m-1} = 0$ và $n_{m+1} = 12$:

$$M_o = 0 + \dfrac{20 - 0}{(20 - 0) + (20 - 12)} \cdot 2 = \dfrac{40}{28} \approx 1{,}43\text{ phút}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Hiệu chỉnh biên trước khi tính trung vị).** Số ngày nghỉ trong năm của $30$ nhân viên được tổng hợp theo các khoảng nguyên: `0–2` ($10$ người), `3–5` ($15$ người), `6–8` ($5$ người). Tính trung vị $M_e$.

**Lời giải.**
Hiệu chỉnh biên $\pm 0{,}5$, ta được bảng liên tiếp: $[-0{,}5; 2{,}5)$ ($10$), $[2{,}5; 5{,}5)$ ($15$), $[5{,}5; 8{,}5)$ ($5$).
Mốc $\dfrac{n}{2} = 15$ rơi vào nhóm thứ hai $[2{,}5; 5{,}5)$ với $u_m = 2{,}5$, $C = 10$, $n_m = 15$ và độ dài $3$:

$$M_e = 2{,}5 + \dfrac{15 - 10}{15} \cdot 3 = 2{,}5 + 1 = 3{,}5\text{ ngày}.$$
</div>

## Ứng dụng

- **Phân tích phổ điểm thi:** Bộ Giáo dục công bố phổ điểm theo từng khoảng điểm ghép nhóm; từ đó các trường đại học dễ dàng tính điểm trung bình, trung vị và phân vị $Q_3$ (top $25\%$) để dự báo điểm chuẩn xét tuyển.
- **Thị trường lao động và nhân sự:** Doanh nghiệp dùng bảng lương ghép nhóm để tính mức lương trung vị (thực tế hơn mức lương trung bình) và mức lương phổ biến nhất ($M_o$) khi tuyển dụng.
- **Viễn thông và dịch vụ khách hàng:** Thống kê thời lượng cuộc gọi hoặc thời gian chờ phục vụ theo nhóm giúp xác định khoảng thời gian cao điểm ($M_o$) để bố trí nhân sự trực tổng đài hợp lí.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa nội suy mốt của mẫu số liệu ghép nhóm]({{ site.baseurl }}/public/images/chapter50/ex_50_02_grouped_mode.svg)

Cho bảng thống kê tiền điện hằng tháng (nghìn đồng) của $20$ hộ gia đình:
$[200; 300)$ ($4$ hộ), $[300; 400)$ ($10$ hộ), $[400; 500)$ ($6$ hộ).
Tính số tiền điện trung bình $\overline{x}$ và mốt $M_o$ của mẫu số liệu ghép nhóm trên.

<details markdown="1">
<summary>Đáp án</summary>

- Giá trị đại diện là $250, 350, 450$:

$$\overline{x} = \dfrac{4 \cdot 250 + 10 \cdot 350 + 6 \cdot 450}{20} = \dfrac{1\,000 + 3\,500 + 2\,700}{20} = \dfrac{7\,200}{20} = 360\text{ nghìn đồng}.$$

- Nhóm chứa mốt là $[300; 400)$ ($n_m = 10, n_{m-1} = 4, n_{m+1} = 6$):

$$M_o = 300 + \dfrac{10 - 4}{(10 - 4) + (10 - 6)} \cdot 100 = 300 + \dfrac{6}{10} \cdot 100 = 360\text{ nghìn đồng}.$$

</details>

### Bậc 2: Hiểu khái niệm

Trong một bảng tần số ghép nhóm gồm $100$ phần tử, tổng tần số của $3$ nhóm đầu tiên là $25$. Không cần dùng công thức nội suy phức tạp, hãy cho biết tứ phân vị thứ nhất $Q_1$ bằng đúng giá trị nào?

<details markdown="1">
<summary>Đáp án</summary>

Mốc vị trí của $Q_1$ là $\dfrac{n}{4} = \dfrac{100}{4} = 25$.
Nhóm thứ $3$ có tần số tích luỹ đúng bằng $25$ (và kết thúc tại đầu mút phải $u_4$). Theo công thức:

$$Q_1 = u_3 + \dfrac{25 - C}{n_3}(u_4 - u_3) = u_3 + \dfrac{n_3}{n_3}(u_4 - u_3) = u_4,$$

tức là $Q_1$ bằng đúng **đầu mút phải** của nhóm thứ $3$ (cũng là đầu mút trái của nhóm thứ $4$)!

</details>

### Bậc 3: Phân tích và Chứng minh

Cho bảng thống kê thời gian chạy $100\text{ m}$ (giây) của $40$ học sinh:
$[12; 13)$ ($5$ em), $[13; 14)$ ($15$ em), $[14; 15)$ ($12$ em), $[15; 16)$ ($8$ em).
1. Tìm $Q_1, Q_2, Q_3$ và khoảng tứ phân vị $\Delta_Q = Q_3 - Q_1$.
2. Hỏi một học sinh chạy hết $16{,}2\text{ giây}$ có bị coi là giá trị bất thường (theo quy tắc $Q_3 + 1{,}5\Delta_Q$) không?

<details markdown="1">
<summary>Đáp án</summary>

Tần số tích luỹ lần lượt là $5, 20, 32, 40$.
1. - $Q_1$ (mốc $10$): nhóm $[13; 14)$, $C = 5, n_m = 15 \implies Q_1 = 13 + \dfrac{10 - 5}{15} \cdot 1 = 13 + \dfrac{1}{3} \approx 13{,}33$.
   - $Q_2$ (mốc $20$): nhóm $[13; 14)$ có tần số tích luỹ đúng bằng $20 \implies Q_2 = 14$.
   - $Q_3$ (mốc $30$): nhóm $[14; 15)$, $C = 20, n_m = 12 \implies Q_3 = 14 + \dfrac{30 - 20}{12} \cdot 1 = 14 + \dfrac{5}{6} \approx 14{,}83$.
   - Khoảng tứ phân vị: $\Delta_Q = \left(14 + \dfrac{5}{6}\right) - \left(13 + \dfrac{1}{3}\right) = 1{,}5$.
2. Ngưỡng trên: $Q_3 + 1{,}5\Delta_Q \approx 14{,}83 + 1{,}5 \cdot 1{,}5 = 17{,}08$.
   Vì $16{,}2 < 17{,}08$ nên $16{,}2\text{ giây}$ **không** phải là giá trị bất thường.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Khi có cùng một tập dữ liệu gốc, hãy so sánh việc tính $M_e$ và $M_o$ từ **mẫu không ghép nhóm** với từ **mẫu ghép nhóm**. Tại sao công thức tính $M_o$ ghép nhóm lại cho ra một giá trị nằm trong $(u_m; u_{m+1})$ ngay cả khi giá trị đó không hề xuất hiện nhiều nhất ở dữ liệu thô ban đầu?

<details markdown="1">
<summary>Đáp án</summary>

| Tiêu chí | Mẫu không ghép nhóm | Mẫu ghép nhóm |
| :--- | :--- | :--- |
| Trung vị ($M_e$) | Giá trị đứng giữa chính xác | Giá trị ước lượng nội suy trong nhóm chứa $\frac{n}{2}$ |
| Mốt ($M_o$) | Giá trị rời rạc có tần số lớn nhất | Giá trị ước lượng đỉnh phân bố trong nhóm đông nhất |

Vì khi chuyển sang bảng ghép nhóm, mọi thông tin chi tiết từng số liệu bên trong $[u_m; u_{m+1})$ đã bị ẩn đi. Công thức mốt ghép nhóm không đếm từng số rời rạc mà ước lượng **đỉnh của đường cong mật độ** dựa trên chiều cao của nhóm đông nhất và hai nhóm lân cận.

</details>

### Bậc 5: Khám phá mở rộng

1. Nếu tất cả các tần số $m_i$ trong bảng ghép nhóm đều tăng gấp đôi (cỡ mẫu tăng từ $n$ lên $2n$, tỉ lệ giữa các nhóm giữ nguyên), thì $\overline{x}$, $M_e$, $Q_1, Q_3$ và $M_o$ có thay đổi không? Vì sao?
2. Có trường hợp nào mà $\overline{x}$, $M_e$ và $M_o$ của một mẫu ghép nhóm **trùng khít** bằng nhau không? (Gợi ý: hãy xét một bảng tần số có tính đối xứng hoàn toàn, chẳng hạn tần số $5, 10, 20, 10, 5$ trên $5$ nhóm liên tiếp đều nhau!)

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính số trung bình của mẫu ghép nhóm: $[0; 10)$ ($4$), $[10; 20)$ ($6$).

<details markdown="1">
<summary>Đáp án</summary>

Giá trị đại diện là $5$ và $15$. $\overline{x} = \dfrac{4 \cdot 5 + 6 \cdot 15}{10} = \dfrac{110}{10} = 11$.

</details>

**Bài tập 2 (Thông hiểu).** Với số liệu ở Ví dụ 1 ($[10; 20)$: $8$; $[20; 30)$: $18$; $[30; 40)$: $14$), hãy tính mốt $M_o$.

<details markdown="1">
<summary>Đáp án</summary>

Nhóm có tần số lớn nhất là $[20; 30)$ ($n_m = 18$, $n_{m-1} = 8$, $n_{m+1} = 14$).
$M_o = 20 + \dfrac{18 - 8}{(18 - 8) + (18 - 14)} \cdot 10 = 20 + \dfrac{10}{14} \cdot 10 \approx 27{,}14$.

</details>

**Bài tập 3 (Vận dụng).** Tiếp tục dùng bảng ở Ví dụ 1 ($n = 40$), tính tứ phân vị thứ nhất $Q_1$.

<details markdown="1">
<summary>Đáp án</summary>

Vị trí $\dfrac{n}{4} = 10$. Nhóm 1 có $8 < 10$, nên nhóm chứa $Q_1$ là $[20; 30)$ ($C = 8, n_m = 18$).
$Q_1 = 20 + \dfrac{10 - 8}{18} \cdot 10 = 20 + \dfrac{20}{18} \approx 21{,}11$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Số trung bình ghép nhóm:** $\overline{x} = \dfrac{\sum m_i c_i}{n}$.
- **Tứ phân vị $Q_p$ ($M_e = Q_2$):** Cộng dồn tần số tích luỹ để tìm nhóm chứa $\dfrac{pn}{4}$, rồi nội suy: $Q_p = u_m + \dfrac{\frac{pn}{4} - C}{n_m}(u_{m+1} - u_m)$.
- **Mốt ghép nhóm:** Tìm nhóm có tần số $n_m$ lớn nhất, rồi tính $M_o = u_m + \dfrac{n_m - n_{m-1}}{(n_m - n_{m-1}) + (n_m - n_{m+1})}(u_{m+1} - u_m)$.
</div>
