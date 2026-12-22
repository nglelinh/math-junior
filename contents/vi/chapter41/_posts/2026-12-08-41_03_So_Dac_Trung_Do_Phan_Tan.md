---
layout: post
title: "Các số đặc trưng đo mức độ phân tán"
chapter: '41'
order: 3
lang: vi
categories:
- chapter41
lesson_type: required
excerpt: "Khoảng biến thiên, khoảng tứ phân vị (phát hiện giá trị bất thường), phương sai s² và độ lệch chuẩn s."
---

Hai bạn học sinh có cùng điểm trung bình môn Toán là $8{,}0$: bạn An đạt các điểm `8, 8, 8, 8` rất ổn định, còn bạn Bình lúc `5`, lúc `10`, lúc `7`, lúc `10`. Nếu chỉ nhìn vào số trung bình, ta không phân biệt được sự khác nhau này. Để đo xem dữ liệu **trải rộng hay tụm sát** quanh giá trị trung tâm, ta cần các số đặc trưng đo **mức độ phân tán**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- tính **khoảng biến thiên ($R$)** và **khoảng tứ phân vị ($\Delta_Q$)**;
- phát hiện **giá trị bất thường (ngoại lai)** nhờ quy tắc $1{,}5 \cdot \Delta_Q$;
- tính **phương sai ($s^2$)** và **độ lệch chuẩn ($s$)** để so sánh độ ổn định, đồng đều giữa hai mẫu số liệu.

</div>

## Bài toán mở đầu

Hai xạ thủ A và B cùng bắn $5$ phát đạn vào bia trong vòng tuyển chọn đội tuyển. Điểm số của xạ thủ A là `8, 8, 8, 8, 8`, còn của xạ thủ B là `5, 10, 6, 10, 9`. Thật trùng hợp, cả hai xạ thủ đều có điểm trung bình đúng bằng $8{,}0$ điểm! Tuy nhiên, huấn luyện viên nhận ra phong độ của A cực kì ổn định, trong khi B bắn lúc rất cao lúc lại tụt xuống thấp.

**Câu hỏi:** Cần dùng thước đo bằng số nào để thể hiện rõ ràng rằng độ biến động điểm số của xạ thủ B lớn hơn xạ thủ A, dù cả hai có cùng điểm trung bình?

## Trực giác và Khám phá

Để đo mức độ "tản mác" của một mẫu số liệu, ta có $4$ thước đo từ đơn giản đến chính xác:

1. **Khoảng biến thiên ($R = x_{\max} - x_{\min}$)** đo khoảng cách từ giá trị nhỏ nhất đến giá trị lớn nhất. Cách này tính cực nhanh, nhưng lại có nhược điểm lớn: chỉ cần một giá trị ngoại lai lọt vào mẫu thì $R$ lập tức phình to dù phần lớn dữ liệu nằm rất sát nhau.
2. **Khoảng tứ phân vị ($\Delta_Q = Q_3 - Q_1$)** khắc phục nhược điểm đó bằng cách đo độ rộng của đúng **$50\%$ số liệu ở vùng giữa** (bỏ qua $25\%$ thấp nhất và $25\%$ cao nhất). Vì không bị ảnh hưởng bởi ngoại lai, $\Delta_Q$ còn được dùng làm chuẩn để phát hiện các **giá trị bất thường** nằm ngoài đoạn $[Q_1 - 1{,}5\Delta_Q;\; Q_3 + 1{,}5\Delta_Q]$.
3. **Phương sai ($s^2$) và Độ lệch chuẩn ($s$)** sử dụng toàn bộ dữ liệu để đo khoảng cách trung bình tới $\overline{x}$. Nhưng tại sao không cộng thẳng các hiệu $(x_i - \overline{x})$? Vì tổng các hiệu đó luôn triệt tiêu bằng $0$ (số lớn hơn $\overline{x}$ cho hiệu dương, số nhỏ hơn $\overline{x}$ cho hiệu âm)! Để tránh triệt tiêu, ta **bình phương** mỗi độ lệch rồi lấy trung bình cộng để được **phương sai $s^2$**. Sau đó, lấy căn bậc hai $s = \sqrt{s^2}$ để đưa đơn vị đo (chẳng hạn $\text{cm}$, $\text{kg}$, điểm) trở lại giống với dữ liệu ban đầu — đó là **độ lệch chuẩn $s$**.

Hãy nhập dãy số liệu bất kì vào công cụ dưới đây rồi bấm **Tính toán** để vẽ ngay biểu đồ hộp (Boxplot) hiển thị $Q_1, Q_2, Q_3$, khoảng tứ phân vị $\Delta_Q$ và độ lệch chuẩn $s$:

{% include interactive-frame.html path="interactives/chapter41/boxplot-builder.html" title="Minh hoạ: Biểu đồ hộp và độ lệch chuẩn" description="Tính toán trực tiếp tứ phân vị, biểu đồ hộp và độ lệch chuẩn từ dãy số liệu." height="280px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Khoảng biến thiên, khoảng tứ phân vị và giá trị bất thường).**
- **Khoảng biến thiên:** $R = x_{\max} - x_{\min}$.
- **Khoảng tứ phân vị:** $\Delta_Q = Q_3 - Q_1$.
- **Giá trị bất thường (ngoại lai):** là những giá trị $x$ nằm ngoài đoạn $[Q_1 - 1{,}5\Delta_Q;\; Q_3 + 1{,}5\Delta_Q]$, tức là $x < Q_1 - 1{,}5\Delta_Q$ hoặc $x > Q_3 + 1{,}5\Delta_Q$.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Phương sai và độ lệch chuẩn).** Cho mẫu số liệu $x_1, x_2, \ldots, x_n$ có số trung bình $\overline{x}$:
- **Phương sai:**

$$s^2 = \dfrac{(x_1 - \overline{x})^2 + (x_2 - \overline{x})^2 + \ldots + (x_n - \overline{x})^2}{n}.$$

- **Độ lệch chuẩn:** $s = \sqrt{s^2}$.

Phương sai $s^2$ và độ lệch chuẩn $s$ càng **nhỏ** thì số liệu càng **đồng đều, ổn định** (ít phân tán quanh số trung bình).
</div>

<div class="textbook-statement" markdown="1">
**Công thức phương sai theo bảng tần số.** Nếu giá trị $x_i$ xuất hiện với tần số $n_i$ ($i = 1, \ldots, k$ và $n = n_1 + \ldots + n_k$), thì:

$$s^2 = \dfrac{n_1(x_1 - \overline{x})^2 + n_2(x_2 - \overline{x})^2 + \ldots + n_k(x_k - \overline{x})^2}{n}.$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
- **Quên lấy căn bậc hai khi tính độ lệch chuẩn:** Nhiều bạn tính ra $s^2$ rồi kết luận luôn đó là độ lệch chuẩn $s$. Nhớ rằng độ lệch chuẩn là $s = \sqrt{s^2}$ và luôn mang cùng đơn vị với dữ liệu gốc.
- **Dùng khoảng biến thiên $R$ khi mẫu có giá trị ngoại lai:** Một giá trị lỗi hoặc bất thường sẽ làm $R$ tăng vọt, không còn phản ánh đúng độ phân tán của đa số dữ liệu; khi đó phải dùng $\Delta_Q$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (So sánh độ ổn định của hai xạ thủ).** Tính phương sai và độ lệch chuẩn điểm số của hai xạ thủ trong bài toán mở đầu:
- Xạ thủ A: `8, 8, 8, 8, 8`
- Xạ thủ B: `5, 10, 6, 10, 9`

**Lời giải.**
Cả hai xạ thủ đều có $\overline{x}_A = \overline{x}_B = 8$.
- Với xạ thủ A: mọi điểm đều bằng $8$ nên $s_A^2 = 0 \implies s_A = 0$.
- Với xạ thủ B:

$$s_B^2 = \dfrac{(5 - 8)^2 + (10 - 8)^2 + (6 - 8)^2 + (10 - 8)^2 + (9 - 8)^2}{5} = \dfrac{9 + 4 + 4 + 4 + 1}{5} = \dfrac{22}{5} = 4{,}4.$$

Suy ra $s_B = \sqrt{4{,}4} \approx 2{,}10$. Vì $s_A < s_B$ nên xạ thủ A bắn ổn định hơn hẳn xạ thủ B.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Khoảng biến thiên, khoảng tứ phân vị và phát hiện ngoại lai).** Cho mẫu số liệu đã sắp xếp: `10, 12, 14, 15, 16, 18, 20, 42` ($n = 8$). Tính $R$, $\Delta_Q$ và kiểm tra xem $42$ có phải là giá trị bất thường không.

**Lời giải.**
- Khoảng biến thiên: $R = 42 - 10 = 32$.
- Tứ phân vị: $Q_1 = \dfrac{12 + 14}{2} = 13$, $Q_3 = \dfrac{18 + 20}{2} = 19 \implies \Delta_Q = 19 - 13 = 6$.
- Ngưỡng phát hiện ngoại lai:
  - Ngưỡng dưới: $Q_1 - 1{,}5\Delta_Q = 13 - 1{,}5 \cdot 6 = 4$.
  - Ngưỡng trên: $Q_3 + 1{,}5\Delta_Q = 19 + 1{,}5 \cdot 6 = 28$.

Vì $42 > 28$ nên $x = 42$ là **giá trị bất thường (ngoại lai)**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tính phương sai và độ lệch chuẩn từ bảng tần số).** Số lỗi chính tả trong một bài văn của $10$ học sinh được ghi lại như sau:

| Số lỗi ($x_i$) | $0$ | $1$ | $2$ | $3$ |
| :--- | :---: | :---: | :---: | :---: |
| Số học sinh ($n_i$) | $2$ | $4$ | $3$ | $1$ |

Tính phương sai $s^2$ và độ lệch chuẩn $s$.

**Lời giải.**
- Số lỗi trung bình: $\overline{x} = \dfrac{2 \cdot 0 + 4 \cdot 1 + 3 \cdot 2 + 1 \cdot 3}{10} = \dfrac{13}{10} = 1{,}3$ lỗi.
- Phương sai:

$$s^2 = \dfrac{2(0 - 1{,}3)^2 + 4(1 - 1{,}3)^2 + 3(2 - 1{,}3)^2 + 1(3 - 1{,}3)^2}{10} = \dfrac{2 \cdot 1{,}69 + 4 \cdot 0{,}09 + 3 \cdot 0{,}49 + 1 \cdot 2{,}89}{10} = \dfrac{8{,}1}{10} = 0{,}81.$$

- Độ lệch chuẩn: $s = \sqrt{0{,}81} = 0{,}9$ lỗi.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Khi cộng thêm cùng một số vào mọi phần tử).** Một mẫu số liệu có độ lệch chuẩn là $s = 2{,}5$. Nếu cộng thêm $10$ vào mỗi giá trị của mẫu đó thì phương sai và độ lệch chuẩn mới bằng bao nhiêu?

**Lời giải.**
Khi cộng thêm $10$ vào mọi phần tử $x_i$, số trung bình $\overline{x}$ cũng tăng thêm $10$. Do đó hiệu $(x_i + 10) - (\overline{x} + 10) = x_i - \overline{x}$ **không đổi**. Vì vậy phương sai và độ lệch chuẩn mới vẫn giữ nguyên: $s_{\text{mới}} = 2{,}5$ và $s^2_{\text{mới}} = 6{,}25$.
</div>

## Ứng dụng

- **Kiểm soát chất lượng sản xuất:** Trong nhà máy sản xuất linh kiện điện tử hay bu-lông, hai dây chuyền có cùng kích thước trung bình nhưng dây chuyền nào có độ lệch chuẩn $s$ nhỏ hơn sẽ cho ra sản phẩm đồng đều và ít phế phẩm hơn.
- **Tài chính và đầu tư:** Độ lệch chuẩn của tỉ suất sinh lời theo tháng là thước đo phổ biến nhất cho **mức độ rủi ro** của một cổ phiếu hoặc quỹ đầu tư: $s$ càng lớn thì giá càng biến động mạnh.
- **Khoa học dữ liệu:** Trước khi phân tích hay huấn luyện mô hình dự báo, kĩ sư dữ liệu dùng biểu đồ hộp (Boxplot) và quy tắc $1{,}5\Delta_Q$ để tự động phát hiện các điểm dữ liệu lỗi cảm biến hoặc nhập sai.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa khoảng biến thiên, tứ phân vị và độ lệch chuẩn]({{ site.baseurl }}/public/images/chapter41/ex_41_03_dispersion_sd.svg)

Tính khoảng biến thiên $R$, khoảng tứ phân vị $\Delta_Q$, phương sai $s^2$ và độ lệch chuẩn $s$ của mẫu số liệu: `4, 6, 8, 8, 10, 12` ($n = 6$, làm tròn $s$ đến $2$ chữ số thập phân).

<details markdown="1">
<summary>Đáp án</summary>

- $R = 12 - 4 = 8$.
- Nửa trái `4, 6, 8` $\implies Q_1 = 6$; nửa phải `8, 10, 12` $\implies Q_3 = 10 \implies \Delta_Q = 10 - 6 = 4$.
- $\overline{x} = \dfrac{4 + 6 + 8 + 8 + 10 + 12}{6} = \dfrac{48}{6} = 8$.
- $s^2 = \dfrac{(-4)^2 + (-2)^2 + 0^2 + 0^2 + 2^2 + 4^2}{6} = \dfrac{16 + 4 + 0 + 0 + 4 + 16}{6} = \dfrac{40}{6} \approx 6{,}67$.
- $s = \sqrt{\dfrac{20}{3}} \approx 2{,}58$.

</details>

### Bậc 2: Hiểu khái niệm

Một lớp học có $30$ học sinh cùng làm một bài kiểm tra và **tất cả $30$ bạn** đều đạt đúng $9$ điểm. Hãy cho biết khoảng biến thiên $R$, khoảng tứ phân vị $\Delta_Q$, phương sai $s^2$ và độ lệch chuẩn $s$ của bảng điểm này bằng bao nhiêu?

<details markdown="1">
<summary>Đáp án</summary>

Vì mọi giá trị đều giống hệt nhau và bằng $9$ (không có sự chênh lệch nào), ta có:
$R = 9 - 9 = 0$, $\Delta_Q = 9 - 9 = 0$, $s^2 = 0$ và $s = 0$.

</details>

### Bậc 3: Phân tích và Chứng minh

Cho mẫu số liệu gồm $n$ giá trị $x_1, x_2, \ldots, x_n$ có phương sai là $s^2$ và độ lệch chuẩn là $s$. Nếu nhân **tất cả** các giá trị của mẫu với một số dương $k$ (ví dụ đổi đơn vị đo từ mét sang xăng-ti-mét với $k = 100$), chứng minh rằng:
1. Số trung bình mới bằng $k\overline{x}$.
2. Phương sai mới bằng $k^2 s^2$ và độ lệch chuẩn mới bằng $k s$.

<details markdown="1">
<summary>Đáp án</summary>

1. $\overline{x}_{\text{mới}} = \dfrac{k x_1 + k x_2 + \ldots + k x_n}{n} = k \cdot \dfrac{x_1 + \ldots + x_n}{n} = k\overline{x}$.
2. Thay vào công thức phương sai:

$$s_{\text{mới}}^2 = \dfrac{\sum_{i=1}^n (k x_i - k\overline{x})^2}{n} = \dfrac{k^2 \sum_{i=1}^n (x_i - \overline{x})^2}{n} = k^2 s^2.$$

Lấy căn bậc hai (với $k > 0$), ta được $s_{\text{mới}} = \sqrt{k^2 s^2} = k s$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh ba thước đo mức độ phân tán $R$, $\Delta_Q$ và $s$ theo các tiêu chí: có dùng toàn bộ dữ liệu không, có bị ảnh hưởng bởi ngoại lai không, và khi nào nên sử dụng. Cho biết nhận định sau đúng hay sai: *"Nếu hai mẫu số liệu có cùng khoảng biến thiên $R$ thì chúng có độ lệch chuẩn $s$ bằng nhau."*

<details markdown="1">
<summary>Đáp án</summary>

| Thước đo | Dùng toàn bộ dữ liệu? | Bị ảnh hưởng bởi ngoại lai? | Khi nào ưu tiên dùng? |
| :--- | :--- | :--- | :--- |
| Khoảng biến thiên ($R$) | Không (chỉ dùng $\min, \max$) | Rất mạnh | Đánh giá nhanh biên độ toàn mẫu |
| Khoảng tứ phân vị ($\Delta_Q$) | Không (chỉ dùng $Q_1, Q_3$) | Không | Mẫu có ngoại lai, vẽ Boxplot |
| Độ lệch chuẩn ($s$) | Có | Có | Mẫu đối xứng, cần đo độ ổn định chính xác |

Nhận định trên **sai**. Ví dụ mẫu `0, 5, 5, 5, 10` và mẫu `0, 0, 5, 10, 10` đều có $R = 10 - 0 = 10$ và $\overline{x} = 5$, nhưng mẫu thứ hai phân tán ra hai đầu nhiều hơn nên có độ lệch chuẩn lớn hơn ($s_2 = \sqrt{20} > s_1 = \sqrt{10}$).

</details>

### Bậc 5: Khám phá mở rộng

1. Nếu ta tính thêm một giá trị ngoại lai rất lớn vào một mẫu số liệu, tại sao khoảng tứ phân vị $\Delta_Q$ hầu như không thay đổi, còn độ lệch chuẩn $s$ lại tăng lên đáng kể?
2. Trong thực tế, làm thế nào để nhận biết một điểm số cao bất thường (như $9{,}8$ điểm trong một bài thi khó) là "tài năng thực sự" hay là "lỗi nhập điểm" khi quy tắc $1{,}5\Delta_Q$ đều gắn nhãn cả hai là giá trị bất thường?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính khoảng biến thiên và khoảng tứ phân vị của mẫu: `2, 4, 6, 8, 10, 12, 14`.

<details markdown="1">
<summary>Đáp án</summary>

$R = 14 - 2 = 12$.
$Q_2 = 8$, $Q_1 = 4$, $Q_3 = 12 \implies \Delta_Q = 12 - 4 = 8$.

</details>

**Bài tập 2 (Thông hiểu).** Tính phương sai và độ lệch chuẩn của mẫu điểm: `6, 7, 8, 9, 10`.

<details markdown="1">
<summary>Đáp án</summary>

Số trung bình $\overline{x} = \dfrac{6 + 7 + 8 + 9 + 10}{5} = 8$.
Phương sai: $s^2 = \dfrac{(-2)^2 + (-1)^2 + 0^2 + 1^2 + 2^2}{5} = \dfrac{4 + 1 + 0 + 1 + 4}{5} = 2$.
Độ lệch chuẩn: $s = \sqrt{2} \approx 1{,}41$.

</details>

**Bài tập 3 (Vận dụng).** Một mẫu có $Q_1 = 20, Q_3 = 32$. Hỏi giá trị $x = 55$ có phải là giá trị bất thường (ngoại lai) không?

<details markdown="1">
<summary>Đáp án</summary>

$\Delta_Q = 32 - 20 = 12$. Ngưỡng trên: $Q_3 + 1{,}5\Delta_Q = 32 + 1{,}5 \cdot 12 = 50$.
Vì $55 > 50$ nên $x = 55$ là **giá trị bất thường**.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Khoảng biến thiên** $R = x_{\max} - x_{\min}$ dễ bị ảnh hưởng bởi ngoại lai; **khoảng tứ phân vị** $\Delta_Q = Q_3 - Q_1$ bền vững hơn và dùng để phát hiện ngoại lai ngoài đoạn $[Q_1 - 1{,}5\Delta_Q;\; Q_3 + 1{,}5\Delta_Q]$.
- **Phương sai** $s^2$ và **độ lệch chuẩn** $s = \sqrt{s^2}$ đo độ phân tán quanh $\overline{x}$; $s$ càng nhỏ thì mẫu càng ổn định, đồng đều.
</div>
