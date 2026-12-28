---
layout: post
title: "Phương sai và độ lệch chuẩn của mẫu ghép nhóm"
chapter: '56'
order: 2
lang: vi
categories:
- chapter56
lesson_type: required
excerpt: "Công thức tính phương sai s² và độ lệch chuẩn s của mẫu số liệu ghép nhóm thông qua giá trị đại diện để đánh giá rủi ro và độ ổn định."
---

Khi đầu tư tài chính hay kiểm soát chất lượng công nghiệp, người ta không chỉ quan tâm đến lợi nhuận trung bình mà còn phải đo mức độ biến động quanh giá trị trung bình đó. Khác với $R$ chỉ nhìn hai đầu mút hay $\Delta_Q$ chỉ xét $50\%$ ở giữa, **phương sai** và **độ lệch chuẩn** sử dụng toàn bộ các nhóm số liệu (thông qua giá trị đại diện) để đo chính xác độ phân tán này.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- tính được số trung bình cộng $\bar{x}$, **phương sai** $s^2$ và **độ lệch chuẩn** $s$ của mẫu số liệu ghép nhóm;
- áp dụng thành thạo công thức tính nhanh $s^2 = \dfrac{1}{n}\sum_{i=1}^k n_i c_i^2 - \bar{x}^2$;
- sử dụng độ lệch chuẩn để so sánh mức độ rủi ro, độ ổn định hoặc sự đồng đều giữa hai tập dữ liệu có cùng trung bình.

</div>

## Bài toán mở đầu

Hai máy sản xuất A và B cùng sản xuất loại bu-lông có đường kính chuẩn $22\text{ mm}$. Sau khi kiểm tra $20$ sản phẩm của mỗi máy, kết quả cho thấy cả hai máy đều có đường kính trung bình đúng bằng $22\text{ mm}$. Tuy nhiên, các sản phẩm của máy A tập trung gần hết ở nhóm $[21; 23)$, còn sản phẩm của máy B lại dạt sang hai phía $[19; 21)$ và $[23; 25)$.

**Câu hỏi:** Nếu chỉ dựa vào số trung bình $\bar{x} = 22\text{ mm}$, ta không thể phân biệt hai máy. Làm thế nào để xây dựng một con số duy nhất đo "khoảng cách lệch trung bình" của tất cả các nhóm dữ liệu quanh $\bar{x}$ mà không bị các độ lệch âm và dương triệt tiêu lẫn nhau?

## Trực giác và Khám phá

Nếu ta thử tính tổng các độ lệch $(c_i - \bar{x})$ nhân với tần số $n_i$, các giá trị lớn hơn $\bar{x}$ (mang dấu $+$) và nhỏ hơn $\bar{x}$ (mang dấu $-$) sẽ **triệt tiêu nhau về đúng $0$** ($\sum n_i(c_i - \bar{x}) = 0$)!

Để mọi độ lệch đều góp phần vào mức độ phân tán mà không bị triệt tiêu, toán học **bình phương** từng độ lệch lên: $(c_i - \bar{x})^2 \ge 0$, rồi lấy trung bình cộng của các bình phương đó — kết quả thu được chính là **phương sai $s^2$**:

$$s^2 = \dfrac{1}{n}\sum_{i=1}^k n_i (c_i - \bar{x})^2.$$

Tuy nhiên, bình phương làm đơn vị bị biến đổi (ví dụ từ `giờ` thành `giờ²`, hoặc từ `mm` thành `mm²`). Do đó ta lấy căn bậc hai của phương sai để đưa về đúng đơn vị ban đầu — đó chính là **độ lệch chuẩn $s = \sqrt{s^2}$**! Độ lệch chuẩn $s$ càng nhỏ thì dữ liệu càng co cụm sát quanh $\bar{x}$ (càng ổn định); $s$ càng lớn thì dữ liệu càng phân tán (rủi ro/biến động càng cao).

Hãy điều chỉnh độ phân tán của hai quỹ đầu tư có cùng mức lợi nhuận trung bình dưới đây để xem phương sai và độ lệch chuẩn thay đổi ra sao trên biểu đồ phân phối:

{% include interactive-frame.html path="interactives/chapter56/variance-compare.html" title="Minh hoạ: So sánh phương sai hai quỹ" description="Điều chỉnh độ trải rộng của hai quỹ để quan sát thay đổi của phương sai và độ lệch chuẩn." height="450px" %}

<div class="reel-video-card" style="max-width:420px;margin:1.25rem auto;">
  <video controls playsinline preload="metadata" style="width:100%;border-radius:14px;background:#060914;box-shadow:0 10px 30px rgba(0,0,0,0.35);">
    <source src="{{ site.baseurl }}/public/videos/reels/mj-5602-variance-stddev.mp4" type="video/mp4">
    <track kind="subtitles" srclang="vi" label="Tiếng Việt" src="{{ site.baseurl }}/public/videos/reels/mj-5602-variance-stddev.vtt">
  </video>
</div>

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Số trung bình, phương sai và độ lệch chuẩn của mẫu ghép nhóm).** Xét mẫu số liệu ghép nhóm gồm $k$ nhóm $[a_i; a_{i+1})$ với tần số $n_i$ ($n = \sum_{i=1}^k n_i$) và **giá trị đại diện** $c_i = \dfrac{a_i + a_{i+1}}{2}$:
1. **Số trung bình cộng:**

   $$\bar{x} = \dfrac{n_1 c_1 + n_2 c_2 + \dots + n_k c_k}{n}.$$

2. **Phương sai:**

   $$s^2 = \dfrac{1}{n}\sum_{i=1}^k n_i (c_i - \bar{x})^2.$$

3. **Độ lệch chuẩn:**

   $$s = \sqrt{s^2}.$$

</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Công thức tính nhanh phương sai).** Phương sai của mẫu số liệu ghép nhóm có thể tính nhanh bằng công thức:

$$s^2 = \left(\dfrac{1}{n}\sum_{i=1}^k n_i c_i^2\right) - \bar{x}^2.$$

*(Chứng minh ngắn gọn: khai triển $n_i(c_i - \bar{x})^2 = n_i c_i^2 - 2\bar{x}n_i c_i + n_i\bar{x}^2$, lấy tổng rồi chia cho $n$ ta được $\dfrac{1}{n}\sum n_i c_i^2 - 2\bar{x}^2 + \bar{x}^2 = \dfrac{1}{n}\sum n_i c_i^2 - \bar{x}^2$.)*
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi thường gặp cần tránh:**
1. **Quên lấy căn bậc hai khi đề hỏi độ lệch chuẩn $s$ (hoặc ngược lại):** Phương sai là $s^2$, còn độ lệch chuẩn là $s = \sqrt{s^2}$ (có cùng đơn vị với dữ liệu gốc).
2. **Quên bình phương $c_i$ hoặc quên bình phương $\bar{x}$ trong công thức tính nhanh:** Công thức đúng là $\dfrac{1}{n}\sum n_i c_i^2 - \bar{x}^2$ (lưu ý chỉ $c_i$ bình phương, còn tần số $n_i$ **không** bình phương!).
3. **Tính sai giá trị đại diện $c_i$:** Luôn tính $c_i = \dfrac{\text{đầu mút trái} + \text{đầu mút phải}}{2}$.
4. **Dùng $s^2$ làm tròn để tính $s$:** Khi làm tròn, nên giữ nguyên giá trị chính xác (hoặc nhiều chữ số thập phân) của $s^2$ rồi mới lấy căn để tránh sai số làm tròn kép.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính $\bar{x}$, $s^2$ và $s$ bằng công thức tính nhanh).** Thống kê số giờ tự học mỗi tuần của $20$ học sinh:

| Số giờ | $[2; 4)$ | $[4; 6)$ | $[6; 8)$ | $[8; 10)$ |
| :--- | :---: | :---: | :---: | :---: |
| Giá trị đại diện ($c_i$) | $3$ | $5$ | $7$ | $9$ |
| Số học sinh ($n_i$) | $2$ | $8$ | $7$ | $3$ |

Tính số trung bình $\bar{x}$, phương sai $s^2$ và độ lệch chuẩn $s$ (làm tròn đến hàng phần trăm).

**Lời giải.**
- **Số trung bình:**

  $$\bar{x} = \dfrac{2\cdot 3 + 8\cdot 5 + 7\cdot 7 + 3\cdot 9}{20} = \dfrac{6 + 40 + 49 + 27}{20} = \dfrac{122}{20} = 6{,}1\text{ (giờ)}.$$

- **Trung bình các bình phương:**

  $$\dfrac{1}{20}(2\cdot 3^2 + 8\cdot 5^2 + 7\cdot 7^2 + 3\cdot 9^2) = \dfrac{18 + 200 + 343 + 243}{20} = \dfrac{804}{20} = 40{,}2.$$

- **Phương sai và độ lệch chuẩn:**

  $$s^2 = 40{,}2 - 6{,}1^2 = 40{,}2 - 37{,}21 = 2{,}99, \qquad s = \sqrt{2{,}99} \approx 1{,}73\text{ (giờ)}.$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Giải quyết Bài toán mở đầu — So sánh độ ổn định của hai máy).** Đường kính (mm) của $20$ bu-lông do máy A và máy B sản xuất được thống kê như sau:

| Đường kính (mm) | $[19; 21)$ | $[21; 23)$ | $[23; 25)$ |
| :--- | :---: | :---: | :---: |
| Giá trị đại diện ($c_i$) | $20$ | $22$ | $24$ |
| Số sản phẩm máy A | $4$ | $12$ | $4$ |
| Số sản phẩm máy B | $8$ | $4$ | $8$ |

So sánh độ lệch chuẩn của hai máy và cho biết máy nào sản xuất đồng đều hơn.

**Lời giải.**
- **Cả hai máy đều có trung bình $\bar{x}_A = \bar{x}_B = 22\text{ mm}$** (vì phân bố đối xứng quanh $22$).
- Dùng công thức định nghĩa cho gọn (vì $c_i - \bar{x}$ là các số nguyên $-2, 0, 2$):
  - **Máy A:** $s_A^2 = \dfrac{4(-2)^2 + 12\cdot 0^2 + 4(2)^2}{20} = \dfrac{16 + 0 + 16}{20} = 1{,}6 \implies s_A = \sqrt{1{,}6} \approx 1{,}26\text{ mm}$.
  - **Máy B:** $s_B^2 = \dfrac{8(-2)^2 + 4\cdot 0^2 + 8(2)^2}{20} = \dfrac{32 + 0 + 32}{20} = 3{,}2 \implies s_B = \sqrt{3{,}2} \approx 1{,}79\text{ mm}$.

Vì $s_A < s_B$ ($1{,}26 < 1{,}79$) nên **máy A** sản xuất các bu-lông có kích thước đồng đều và ổn định hơn máy B.
</div>

## Ứng dụng

Phương sai và độ lệch chuẩn là thước đo phân tán quan trọng nhất trong thống kê hiện đại:

- **Tài chính và Quản trị rủi ro:** Hai cổ phiếu có cùng mức sinh lời trung bình hằng năm, nhưng cổ phiếu nào có độ lệch chuẩn $s$ lớn hơn thì giá biến động mạnh hơn và rủi ro thua lỗ cao hơn.
- **Kĩ thuật và Quản lí chất lượng (Six Sigma):** Trong sản xuất linh kiện điện tử, kĩ sư dùng độ lệch chuẩn $s$ để đảm bảo $99{,}7\%$ sản phẩm nằm trong dải cho phép $[\bar{x} - 3s;\; \bar{x} + 3s]$.
- **Khoa học dữ liệu:** Trước khi đưa dữ liệu vào các mô hình học máy, người ta thường thực hiện chuẩn hoá Z-score: $z = \dfrac{x - \bar{x}}{s}$, biến mọi đặc trưng về cùng thang đo có trung bình $0$ và độ lệch chuẩn $1$.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa tính phương sai và độ lệch chuẩn mẫu ghép nhóm]({{ site.baseurl }}/public/images/chapter56/ex_56_02_grouped_sd.svg)

**Bài 1.** Tính số trung bình $\bar{x}$, phương sai $s^2$ và độ lệch chuẩn $s$ của mẫu số liệu ghép nhóm sau (làm tròn đến hàng phần trăm):

| Nhóm | $[0; 10)$ | $[10; 20)$ | $[20; 30)$ | $[30; 40)$ |
| :--- | :---: | :---: | :---: | :---: |
| Tần số ($n_i$) | $3$ | $7$ | $6$ | $4$ |

<details markdown="1">
<summary>Đáp án</summary>

Giá trị đại diện: $c_1 = 5, c_2 = 15, c_3 = 25, c_4 = 35$; cỡ mẫu $n = 20$.
- $\bar{x} = \dfrac{3\cdot 5 + 7\cdot 15 + 6\cdot 25 + 4\cdot 35}{20} = \dfrac{15 + 105 + 150 + 140}{20} = \dfrac{410}{20} = 20{,}5$.
- $\dfrac{1}{20}(3\cdot 5^2 + 7\cdot 15^2 + 6\cdot 25^2 + 4\cdot 35^2) = \dfrac{75 + 1575 + 3750 + 4900}{20} = \dfrac{10300}{20} = 515$.
- $s^2 = 515 - 20{,}5^2 = 515 - 420{,}25 = 94{,}75$.
- $s = \sqrt{94{,}75} \approx 9{,}73$.

</details>

**Bài 2.** Một mẫu số liệu ghép nhóm có cỡ mẫu $n = 10$, $\sum_{i=1}^k n_i c_i = 150$ và $\sum_{i=1}^k n_i c_i^2 = 2\,410$. Tính phương sai $s^2$ và độ lệch chuẩn $s$ của mẫu số liệu đó.

<details markdown="1">
<summary>Đáp án</summary>

- $\bar{x} = \dfrac{150}{10} = 15$.
- $s^2 = \dfrac{2\,410}{10} - 15^2 = 241 - 225 = 16$.
- $s = \sqrt{16} = 4$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Nếu nhân tất cả các đầu mút của một mẫu số liệu ghép nhóm với một hằng số dương $k > 0$ (ví dụ đổi đơn vị chiều cao từ mét sang centimét bằng cách nhân $100$), thì số trung bình $\bar{x}$, phương sai $s^2$ và độ lệch chuẩn $s$ thay đổi như thế nào?

<details markdown="1">
<summary>Đáp án</summary>

- Khi nhân mọi đầu mút với $k$, giá trị đại diện mới là $c_i' = k c_i$, nên số trung bình mới là $\bar{x}' = k\bar{x}$.
- Phương sai mới: $s'^2 = \dfrac{1}{n}\sum n_i (k c_i - k\bar{x})^2 = k^2 \cdot \dfrac{1}{n}\sum n_i (c_i - \bar{x})^2 = k^2 s^2$ (tăng **$k^2$ lần**).
- Độ lệch chuẩn mới: $s' = \sqrt{k^2 s^2} = k \cdot s$ (tăng **$k$ lần**, cùng tỉ lệ với đơn vị đo!).

</details>

**Bài 4.** Có thể xảy ra trường hợp một mẫu số liệu ghép nhóm có phương sai $s^2 = 0$ không? Khi nào điều đó xảy ra?

<details markdown="1">
<summary>Đáp án</summary>

**Có thể**, nhưng chỉ trong trường hợp rất đặc biệt là **toàn bộ $n$ phần tử của mẫu đều rơi vào cùng một nhóm duy nhất** (tất cả các nhóm khác đều có tần số $n_i = 0$). Khi đó $\bar{x} = c_1$ và $s^2 = \dfrac{n(c_1 - c_1)^2}{n} = 0$. Nếu có ít nhất $2$ nhóm có tần số $> 0$ thì chắc chắn $s^2 > 0$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Chứng minh công thức tính nhanh phương sai từ định nghĩa:

$$s^2 = \dfrac{1}{n}\sum_{i=1}^k n_i (c_i - \bar{x})^2 = \left(\dfrac{1}{n}\sum_{i=1}^k n_i c_i^2\right) - \bar{x}^2.$$

<details markdown="1">
<summary>Đáp án</summary>

Khai triển bình phương trong tổng:

$$s^2 = \dfrac{1}{n}\sum_{i=1}^k n_i (c_i^2 - 2\bar{x}c_i + \bar{x}^2) = \dfrac{1}{n}\sum_{i=1}^k n_i c_i^2 - 2\bar{x}\left(\dfrac{1}{n}\sum_{i=1}^k n_i c_i\right) + \bar{x}^2\left(\dfrac{1}{n}\sum_{i=1}^k n_i\right).$$

Nhận thấy $\dfrac{1}{n}\sum_{i=1}^k n_i c_i = \bar{x}$ và $\dfrac{1}{n}\sum_{i=1}^k n_i = \dfrac{n}{n} = 1$, thay vào ta được:

$$s^2 = \left(\dfrac{1}{n}\sum_{i=1}^k n_i c_i^2\right) - 2\bar{x}^2 + \bar{x}^2 = \left(\dfrac{1}{n}\sum_{i=1}^k n_i c_i^2\right) - \bar{x}^2.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 6.** Khi nào ta nên dùng **khoảng tứ phân vị $\Delta_Q$**, và khi nào nên dùng **độ lệch chuẩn $s$** để đo độ phân tán của một mẫu số liệu ghép nhóm? Hãy xét trường hợp bảng thu nhập có một vài tỉ phú (giá trị ngoại lệ rất lớn) so với bảng điểm thi hoặc kích thước sản phẩm phân bố cân đối.

<details markdown="1">
<summary>Đáp án</summary>

- Nên dùng **khoảng tứ phân vị $\Delta_Q$** khi dữ liệu bị **lệch mạnh hoặc có giá trị ngoại lệ** (như thu nhập có vài tỉ phú), vì $\Delta_Q$ không bị các giá trị quá lớn ở hai đầu kéo lệch.
- Nên dùng **độ lệch chuẩn $s$** khi dữ liệu **phân bố cân đối, ít ngoại lệ** (như điểm thi chuẩn hoá, kích thước sản phẩm công nghiệp), vì $s$ tận dụng đầy đủ thông tin của mọi nhóm số liệu và có nhiều tính chất đại số đẹp cho các phép suy luận thống kê tiếp theo.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 7 (Câu hỏi mở).** Hãy tưởng tượng hai lớp học có cùng số lượng học sinh và điểm trung bình $\bar{x}$ khác hẳn nhau (ví dụ lớp chuyên Toán có $\bar{x}_1 = 8{,}5;\; s_1 = 0{,}85$ và lớp đại trà có $\bar{x}_2 = 5{,}0;\; s_2 = 0{,}75$). Nếu muốn so sánh **độ phân tán tương đối** khi hai tập dữ liệu có trung bình hoặc đơn vị đo khác nhau (ví dụ so sánh độ biến động của cân nặng theo kg và chiều cao theo cm), người ta thường chia $s$ cho $\bar{x}$ gọi là **hệ số biến thiên** $CV = \dfrac{s}{\lvert \bar{x} \rvert} \cdot 100\%$. Em hãy thử tính $CV$ cho hai lớp trên và nhận xét!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Một mẫu số liệu ghép nhóm có phương sai $s^2 = 12{,}25$. Độ lệch chuẩn $s$ của mẫu đó bằng bao nhiêu?

<details>
<summary>Đáp án</summary>

$s = \sqrt{12{,}25} = 3{,}5$.

</details>

**Bài tập 2 (Thông hiểu).** Điểm kiểm tra môn Toán của $25$ học sinh được cho bởi bảng:

| Điểm | $[4; 6)$ | $[6; 8)$ | $[8; 10)$ |
| :--- | :---: | :---: | :---: |
| Số học sinh | $5$ | $12$ | $8$ |

Tính phương sai và độ lệch chuẩn (làm tròn đến hàng phần trăm).

<details>
<summary>Đáp án</summary>

Giá trị đại diện: $c_1 = 5, c_2 = 7, c_3 = 9$.
- $\bar{x} = \frac{5\cdot 5 + 12\cdot 7 + 8\cdot 9}{25} = \frac{25 + 84 + 72}{25} = \frac{181}{25} = 7{,}24$.
- $\frac{1}{25}(5\cdot 25 + 12\cdot 49 + 8\cdot 81) = \frac{125 + 588 + 648}{25} = \frac{1361}{25} = 54{,}44$.
- $s^2 = 54{,}44 - 7{,}24^2 = 54{,}44 - 52{,}4176 = 2{,}0224 \approx 2{,}02$.
- $s = \sqrt{2{,}0224} \approx 1{,}42$.

</details>

**Bài tập 3 (Vận dụng).** Hai quỹ đầu tư X và Y có lợi nhuận trung bình năm lần lượt là $9{,}5\%$ và $9{,}5\%$, với độ lệch chuẩn lần lượt là $s_X = 2{,}1\%$ và $s_Y = 5{,}4\%$. Nhà đầu tư muốn giảm thiểu rủi ro nên chọn quỹ nào?

<details>
<summary>Đáp án</summary>

Nên chọn **quỹ X**, vì cả hai có cùng lợi nhuận kỳ vọng ($9{,}5\%$) nhưng độ lệch chuẩn của quỹ X nhỏ hơn nhiều ($2{,}1\% < 5{,}4\%$), nghĩa là mức độ biến động rủi ro thấp hơn.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Giá trị đại diện:** $c_i = \dfrac{a_i + a_{i+1}}{2}$; **Số trung bình:** $\bar{x} = \dfrac{1}{n}\sum_{i=1}^k n_i c_i$.
- **Phương sai:** $s^2 = \dfrac{1}{n}\sum_{i=1}^k n_i(c_i - \bar{x})^2 = \left(\dfrac{1}{n}\sum_{i=1}^k n_i c_i^2\right) - \bar{x}^2$.
- **Độ lệch chuẩn:** $s = \sqrt{s^2}$ (cùng đơn vị với dữ liệu gốc; $s$ càng nhỏ thì dữ liệu càng tập trung và ổn định).
</div>
