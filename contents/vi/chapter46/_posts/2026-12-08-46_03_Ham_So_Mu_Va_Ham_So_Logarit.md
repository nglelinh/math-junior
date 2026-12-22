---
layout: post
title: "Hàm số mũ và hàm số logarit"
chapter: '46'
order: 3
lang: vi
categories:
- chapter46
lesson_type: required
excerpt: "Tính chất, đồ thị đối xứng qua đường y = x của hàm số mũ y = a^x và hàm số logarit y = log_a(x), cùng ứng dụng độ pH, độ Richter."
---

Đồ thị hàm số mũ $y = 2^x$ tăng vọt chóng mặt, trong khi đồ thị hàm số logarit $y = \log_2 x$ lại tăng chậm rãi — nhưng khi đặt chung lên một hệ trục toạ độ, hai đường cong đó **đối xứng gương hoàn hảo** qua đường thẳng $y = x$. Đó là vì chúng là hai **hàm số ngược** của nhau, giúp ta mô tả từ sự tăng trưởng bùng nổ đến các thang đo nén số liệu trong tự nhiên.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nắm vững tập xác định, tập giá trị, tiệm cận và chiều biến thiên của hàm số mũ $y = a^x$ và hàm số logarit $y = \log_a x$ theo cơ số ($a > 1$ và $0 < a < 1$);
- nhận diện đồ thị của hai hàm số (điểm cố định, phần tư tọa độ, tính đối xứng qua đường phân giác $y = x$);
- tìm tập xác định của các hàm số mũ và logarit hợp, đồng thời so sánh các giá trị dựa vào tính đơn điệu;
- giải các bài toán thực tế sử dụng thang logarit (độ pH dung dịch, độ lớn động đất Richter, mức cường độ âm decibel).

</div>

## Bài toán mở đầu

Trong tự nhiên, có những đại lượng biến thiên qua hàng chục bậc độ lớn: nồng độ ion $\text{H}^+$ trong nước chanh là $10^{-2}\text{ mol/lít}$, trong nước tinh khiết là $10^{-7}\text{ mol/lít}$, còn trong nước tẩy rửa là $10^{-12}\text{ mol/lít}$ — chênh lệch tới $10$ tỉ lần! Nếu vẽ trên một thước đo tuyến tính thông thường, mọi giá trị nhỏ đều bị dồn bẹp dí sát vạch $0$.

Ngược lại, khi dùng hàm logarit $\text{pH} = -\log[\text{H}^+]$, dải số từ $10^{-14}$ đến $1$ được "nén" gọn đẹp thành thang đo từ $0$ đến $14$! Còn hàm số mũ $y = a^x$ lại làm nhiệm vụ ngược lại: "bung" sự tăng trưởng theo cấp số nhân.

**Câu hỏi:** Hai hàm số $y = a^x$ và $y = \log_a x$ ($0 < a \neq 1$) có hình dáng đồ thị và chiều biến thiên phụ thuộc vào cơ số $a$ như thế nào, và mối liên hệ hình học giữa hai đồ thị đó là gì?

## Trực giác và Khám phá

Để nhớ mọi tính chất của $y = a^x$ và $y = \log_a x$ mà không cần học vẹt, hãy dùng hình ảnh **soi gương qua đường thẳng $y = x$**:

- Vì $y = a^x \iff x = \log_a y$, nếu điểm $(x_0; y_0)$ nằm trên đồ thị $y = a^x$ thì điểm đối xứng $(y_0; x_0)$ chắc chắn nằm trên đồ thị $y = \log_a x$!
- **Hoán đổi Tập xác định và Tập giá trị:** Hàm mũ $y = a^x$ nhận mọi $x \in \mathbb{R}$ và luôn trả về $y > 0$ (đồ thị nằm hoàn toàn **phía trên trục hoành $Ox$**, đi qua $(0; 1)$). Khi soi gương qua $y = x$, trục $Ox$ biến thành trục $Oy$, điểm $(0; 1)$ biến thành $(1; 0)$, nên hàm logarit $y = \log_a x$ chỉ nhận $x \in (0; +\infty)$ (nằm hoàn toàn **bên phải trục tung $Oy$**) và trả về mọi $y \in \mathbb{R}$.
- **Vai trò của cơ số $a$:**
  - Khi **$a > 1$** (ví dụ $2^x, \log_2 x$): cả hai hàm đều **đồng biến** (đồ thị đi lên từ trái sang phải).
  - Khi **$0 < a < 1$** (ví dụ $0{,}5^x, \log_{0{,}5} x$): cả hai hàm đều **nghịch biến** (đồ thị đi xuống từ trái sang phải).

Hãy kéo thanh trượt cơ số $a$ trong mô hình tương tác dưới đây để quan sát $y = a^x$ (xanh) và $y = \log_a x$ (đỏ) luôn đối xứng qua đường thẳng $y = x$, cùng đồng biến khi $a > 1$ hay cùng nghịch biến khi $a < 1$:

{% include interactive-frame.html path="interactives/chapter46/exp-log-mirror.html" title="Minh hoạ: Hàm số mũ và hàm số logarit" description="Thay đổi cơ số a để quan sát tính đối xứng qua y = x và chiều biến thiên." height="330px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hàm số mũ và hàm số logarit).**
Cho số thực dương $a \neq 1$:
- Hàm số dạng **$y = a^x$** được gọi là **hàm số mũ** cơ số $a$.
- Hàm số dạng **$y = \log_a x$** được gọi là **hàm số logarit** cơ số $a$.
</div>

Bảng tổng hợp tính chất của hai hàm số (với $0 < a \neq 1$):

| Tính chất | Hàm số mũ $y = a^x$ | Hàm số logarit $y = \log_a x$ |
| :--- | :--- | :--- |
| **Tập xác định** | $\mathbb{R}$ | $(0; +\infty)$ |
| **Tập giá trị** | $(0; +\infty)$ | $\mathbb{R}$ |
| **Điểm cố định** | $(0; 1)$ | $(1; 0)$ |
| **Tiệm cận** | Trục hoành $Ox$ (tiệm cận ngang) | Trục tung $Oy$ (tiệm cận đứng) |
| **Chiều biến thiên** | Đồng biến khi $a > 1$; nghịch biến khi $0 < a < 1$ | Đồng biến khi $a > 1$; nghịch biến khi $0 < a < 1$ |

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

- **Nhầm hàm mũ $y = a^x$ với hàm luỹ thừa $y = x^\alpha$:** Trong $y = 2^x$, biến $x$ nằm trên **số mũ** (hàm mũ). Trong $y = x^2$, biến $x$ nằm ở **cơ số** (hàm bậc hai). Tương tự, $y = \pi^x$ là hàm mũ cơ số $\pi > 1$ (đồng biến trên $\mathbb{R}$), không phải hàm đa thức!
- **Quên điều kiện xác định của hàm logarit hợp:** Để tìm tập xác định của $y = \log_a f(x)$, phải giải bất phương trình **$f(x) > 0$** (nghiêm ngặt lớn hơn $0$, không lấy dấu "$=$").
- **Đọc nhầm cơ số từ đồ thị:** Nếu đồ thị $y = a^x$ đi lên ($a > 1$), đường nào dốc hơn ở bên phải $Oy$ thì có cơ số $a$ lớn hơn; nhưng ở bên trái $Oy$ ($x < 0$) thì thứ tự lại đảo ngược!
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tìm tập xác định của hàm số mũ và logarit).** Tìm tập xác định của các hàm số sau:
a) $y = 5^{\frac{1}{x - 2}}$; $\qquad$ b) $y = \log_{0{,}5}(9 - x^2)$.

**Lời giải.**
- a) Vì cơ số $5 > 0$ không đổi, hàm số xác định khi và chỉ khi số mũ $\dfrac{1}{x - 2}$ xác định, tức $x - 2 \neq 0 \iff x \neq 2$. Tập xác định: $D = \mathbb{R} \setminus \{2\}$.
- b) Hàm số logarit xác định khi và chỉ khi biểu thức bên trong dương:
  $$9 - x^2 > 0 \iff x^2 < 9 \iff -3 < x < 3.$$
  Tập xác định: $D = (-3; 3)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Độ pH trong Hoá học).** Độ pH của một dung dịch tính theo công thức $\text{pH} = -\log[\text{H}^+]$, với $[\text{H}^+]$ là nồng độ ion hydro ($\text{mol/lít}$). Nước tinh khiết có $[\text{H}^+] = 10^{-7}$ nên $\text{pH} = -\log(10^{-7}) = 7$. Nếu nồng độ $[\text{H}^+]$ tăng gấp $100$ lần lên $10^{-5}\text{ mol/lít}$, độ pH mới bằng bao nhiêu?

**Lời giải.**
Khi $[\text{H}^+] = 10^{-5}$, ta có:
$$\text{pH} = -\log(10^{-5}) = -(-5) = 5$$
(môi trường axit hơn: độ pH giảm đi $2$ đơn vị mỗi khi nồng độ $[\text{H}^+]$ tăng gấp $100$ lần).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (So sánh cơ số dựa vào tính đơn điệu và giá trị tại điểm đặc biệt).** Cho hai hàm số $y = a^x$ và $y = \log_b x$ biết $y = a^x$ nghịch biến trên $\mathbb{R}$ còn $y = \log_b x$ đồng biến trên $(0; +\infty)$. Hãy kết luận về khoảng giá trị của $a$ và $b$, đồng thời so sánh $a^2$ với $a^3$ và $\log_b 2$ với $\log_b 3$.

**Lời giải.**
- Vì $y = a^x$ nghịch biến trên $\mathbb{R}$ nên **$0 < a < 1$**. Khi đó $2 < 3 \implies a^2 > a^3$.
- Vì $y = \log_b x$ đồng biến trên $(0; +\infty)$ nên **$b > 1$**. Khi đó $2 < 3 \implies \log_b 2 < \log_b 3$.
</div>

## Ứng dụng

1. **Mức cường độ âm (Decibel):** Tai người nghe được âm thanh có cường độ từ ngưỡng nghe $I_0 = 10^{-12}\text{ W/m}^2$ đến ngưỡng đau $1\text{ W/m}^2$. Thay vì dùng số quá nhỏ, kĩ sư âm thanh dùng hàm logarit $L = 10\log\left(\dfrac{I}{I_0}\right)\text{ (dB)}$. Một con phố đông đúc có cường độ âm $I = 10^{-4}\text{ W/m}^2$ sẽ có mức cường độ âm:
   $$L = 10\log\left(\dfrac{10^{-4}}{10^{-12}}\right) = 10\log(10^8) = 80\text{ dB}.$$
2. **Tăng trưởng dân số và dịch bệnh:** Trong giai đoạn đầu chưa có giới hạn tài nguyên, số lượng vi khuẩn tăng theo hàm số mũ $N(t) = N_0 \cdot e^{kt}$ ($k > 0$), giải thích vì sao đường cong tăng rất chậm lúc đầu rồi dựng đứng cực nhanh ở giai đoạn sau.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa giao điểm đồ thị hàm mũ và hàm logarit với đường thẳng ngang]({{ site.baseurl }}/public/images/chapter46/ex_46_03_exp_log_intersect.svg)

1. Tìm tập xác định của các hàm số sau:
   a) $y = \log_2(x^2 - 4x + 3)$ $\qquad$ b) $y = \ln(x + 1) + 3^{\sqrt{x}}$

<details markdown="1">
<summary>Đáp án</summary>

- a) Điều kiện: $x^2 - 4x + 3 > 0 \iff x < 1$ hoặc $x > 3$. Tập xác định $D = (-\infty; 1) \cup (3; +\infty)$.
- b) Điều kiện: $x + 1 > 0$ và $x \ge 0 \iff x \ge 0$. Tập xác định $D = [0; +\infty)$.

</details>

2. Tìm tọa độ giao điểm của đồ thị hàm số $y = 2^x$ với đường thẳng $y = 8$, và giao điểm của đồ thị $y = \log_3 x$ với đường thẳng $y = -2$.

<details markdown="1">
<summary>Đáp án</summary>

- $2^x = 8 = 2^3 \implies x = 3$. Giao điểm là $(3; 8)$.
- $\log_3 x = -2 \implies x = 3^{-2} = \dfrac{1}{9}$. Giao điểm là $\left(\dfrac{1}{9}; -2\right)$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa tính đơn điệu của hàm mũ và logarit theo cơ số a]({{ site.baseurl }}/public/images/chapter46/ex_46_03_exp_log_mono.svg)

3. Trong các hàm số sau, hàm số nào **đồng biến**, hàm số nào **nghịch biến** trên tập xác định của nó?
   a) $y = \left(\dfrac{\pi}{3}\right)^x$ $\qquad$ b) $y = \left(\dfrac{e}{3}\right)^x$ $\qquad$ c) $y = \log_{\sqrt{2}} x$ $\qquad$ d) $y = \log_{0{,}2} x$

<details markdown="1">
<summary>Đáp án</summary>

- a) Cơ số $\dfrac{\pi}{3} \approx 1{,}047 > 1 \implies$ **đồng biến** trên $\mathbb{R}$.
- b) Cơ số $0 < \dfrac{e}{3} \approx 0{,}906 < 1 \implies$ **nghịch biến** trên $\mathbb{R}$.
- c) Cơ số $\sqrt{2} > 1 \implies$ **đồng biến** trên $(0; +\infty)$.
- d) Cơ số $0 < 0{,}2 < 1 \implies$ **nghịch biến** trên $(0; +\infty)$.

</details>

4. Tại sao đồ thị hàm số $y = a^x$ ($0 < a \neq 1$) không bao giờ cắt trục hoành $Ox$, và đồ thị hàm số $y = \log_a x$ không bao giờ cắt trục tung $Oy$?

<details markdown="1">
<summary>Đáp án</summary>

- Vì với mọi $x \in \mathbb{R}$, giá trị $a^x$ luôn **dương** ($a^x > 0$), không bao giờ bằng $0$, nên đồ thị $y = a^x$ luôn nằm phía trên $Ox$ (nhận $Ox$ làm tiệm cận ngang).
- Với $y = \log_a x$, điều kiện xác định là $x > 0$, nên đồ thị luôn nằm bên phải $Oy$ và không bao giờ chạm vào đường thẳng $x = 0$ (nhận $Oy$ làm tiệm cận đứng).

</details>

### Bậc 3: Phân tích và Chứng minh

5. Cho ba số thực dương $a, b, c$ khác $1$. Trên cùng một hệ trục tọa độ, ở góc phần tư thứ nhất ($x > 0, y > 0$), đồ thị $y = a^x$ nằm **trên** đồ thị $y = b^x$, còn đồ thị $y = \log_c x$ đi **xuống** khi $x$ tăng. Hãy sắp xếp thứ tự của $a, b, c$ và số $1$ (gợi ý: xét tại $x = 1$).

<details markdown="1">
<summary>Đáp án</summary>

- Hàm $y = \log_c x$ đi xuống nên nghịch biến $\implies 0 < c < 1$.
- Ở miền $x > 0$, xét tại $x = 1$: tung độ của $y = a^x$ là $a^1 = a$, tung độ của $y = b^x$ là $b^1 = b$. Vì đồ thị $y = a^x$ nằm trên $y = b^x$ nên $a > b$. Nếu cả hai cùng tăng trên $x > 0$ thì $a > b > 1$. Vậy $0 < c < 1 < b < a$.

</details>

6. Chứng minh rằng hai đồ thị $y = a^x$ và $y = \left(\dfrac{1}{a}\right)^x$ ($0 < a \neq 1$) đối xứng với nhau qua trục tung $Oy$. Tương tự, hai đồ thị $y = \log_a x$ và $y = \log_{\frac{1}{a}} x$ đối xứng với nhau qua trục nào?

<details markdown="1">
<summary>Đáp án</summary>

- Với mọi điểm $M(x_0; y_0)$ thuộc $y = a^x$ ($y_0 = a^{x_0}$), điểm đối xứng qua $Oy$ là $M'(-x_0; y_0)$. Thay vào hàm $y = \left(\dfrac{1}{a}\right)^x$: $\left(\dfrac{1}{a}\right)^{-x_0} = (a^{-1})^{-x_0} = a^{x_0} = y_0$ (đúng).
- Với logarit: $\log_{\frac{1}{a}} x = \log_{a^{-1}} x = -\log_a x$. Tung độ đổi dấu nên hai đồ thị $y = \log_a x$ và $y = \log_{\frac{1}{a}} x$ đối xứng nhau qua **trục hoành $Ox$**.

</details>

### Bậc 4: So sánh và Tư duy phản biện

7. Bạn Bình kết luận: *"Hàm số $y = \log_2(x^2 + 1)$ có tập xác định là $(0; +\infty)$ giống mọi hàm số logarit khác."* Kết luận này đúng hay sai? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

**Sai!** Điều kiện xác định của $y = \log_2(x^2 + 1)$ là biểu thức bên trong logarit phải dương: $x^2 + 1 > 0$. Vì $x^2 \ge 0$ với mọi $x \in \mathbb{R}$ nên $x^2 + 1 \ge 1 > 0$ luôn đúng với mọi số thực $x$. Do đó tập xác định là **$D = \mathbb{R}$**, không phải $(0; +\infty)$.

</details>

8. Khi muốn biểu diễn dữ liệu về số lượng người dùng mạng xã hội tăng gấp đôi mỗi năm trong $10$ năm, người ta thường vẽ đồ thị trục tung theo **thang logarit** (tức vẽ $\log y$ theo $x$) thay vì vẽ $y$ trực tiếp. Lợi ích của việc vẽ trên thang logarit là gì?

<details markdown="1">
<summary>Đáp án</summary>

Nếu $y = y_0 \cdot 2^x$, khi lấy logarit hai vế ta được $\log y = \log y_0 + (\log 2) x$ — một **đường thẳng**! Thang logarit giúp biến đường cong tăng trưởng mũ quá dốc thành một đường thẳng dễ đọc, dễ nhìn thấy cả giá trị rất nhỏ ở năm đầu lẫn giá trị khổng lồ ở năm cuối trên cùng một khung hình.

</details>

### Bậc 5: Khám phá mở rộng

9. Nếu bạn có một đồ thị của hàm số mũ $y = 2^x$ vẽ trên giấy can trong suốt, làm cách nào chỉ bằng thao tác **gấp tờ giấy** một lần để thu được ngay đồ thị hàm số $y = \log_2 x$? Nếp gấp nằm trên đường thẳng nào?

10. Trong hóa học, nước chanh có $\text{pH} \approx 2$ và cà phê đen có $\text{pH} \approx 5$. Nước chanh có nồng độ axit $[\text{H}^+]$ cao gấp bao nhiêu lần cà phê đen? Tại sao thang $\text{pH}$ lại có dấu trừ ở phía trước ($\text{pH} = -\log[\text{H}^+]$)?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tìm tập xác định của hàm số $y = \log_3(2x - 4)$.

<details markdown="1">
<summary>Đáp án</summary>

Điều kiện $2x - 4 > 0 \iff x > 2$. Tập xác định $D = (2; +\infty)$.

</details>

**Bài tập 2 (Thông hiểu).** So sánh hai số: a) $0{,}7^{3}$ và $0{,}7^{5}$; $\quad$ b) $\log_{0{,}5} 3$ và $\log_{0{,}5} 4$.

<details markdown="1">
<summary>Đáp án</summary>

a) Cơ số $0 < 0{,}7 < 1$ (nghịch biến) và $3 < 5 \implies 0{,}7^3 > 0{,}7^5$.
b) Cơ số $0 < 0{,}5 < 1$ (nghịch biến) và $3 < 4 \implies \log_{0{,}5} 3 > \log_{0{,}5} 4$.

</details>

**Bài tập 3 (Vận dụng).** Theo thang Richter, biên độ rung chấn của trận động đất mạnh $7$ độ lớn gấp bao nhiêu lần trận động đất mạnh $5$ độ (biết $M = \log A - \log A_0$)?

<details markdown="1">
<summary>Đáp án</summary>

$M_1 - M_2 = \log\dfrac{A_1}{A_2} \implies 7 - 5 = 2 = \log\dfrac{A_1}{A_2} \implies \dfrac{A_1}{A_2} = 10^2 = 100$ lần!

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Hàm số mũ $y = a^x$ (TXĐ $\mathbb{R}$, qua $(0; 1)$, tiệm cận ngang $Ox$) và hàm số logarit $y = \log_a x$ (TXĐ $(0; +\infty)$, qua $(1; 0)$, tiệm cận đứng $Oy$) **đối xứng nhau qua đường thẳng $y = x$**.
- Cơ số **$a > 1$** $\implies$ cả hai hàm đều **đồng biến** (giữ chiều bất đẳng thức).
- Cơ số **$0 < a < 1$** $\implies$ cả hai hàm đều **nghịch biến** (đảo chiều bất đẳng thức).

</div>
