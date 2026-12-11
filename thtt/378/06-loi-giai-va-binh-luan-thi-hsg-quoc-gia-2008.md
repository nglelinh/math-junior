---
layout: thtt_article
title: "Lời giải và bình luận các bài toán thi chọn học sinh giỏi Quốc gia THPT năm 2008"
slug: "06-loi-giai-va-binh-luan-thi-hsg-quoc-gia-2008"
section: "Thi chọn HSG Quốc gia"
author: "Nguyễn Khắc Minh (Cục Khảo thí và Kiểm định CLGD – Bộ GD&ĐT)"
issue: 378
month: "12"
year: 2008
magazine_pages: "7–10"
pages: "7–10"
lang: vi
permalink: /thtt/378/06-loi-giai-va-binh-luan-thi-hsg-quoc-gia-2008/
---

## Bài 1

*Hãy xác định số nghiệm của hệ phương trình (ẩn $x, y$) sau:*
$$\begin{cases} x^2 + y^3 = 29 \\ \log_3 x \cdot \log_2 y = 1. \end{cases}$$

**Lời bàn 1.1.** Bài đã ra là trường hợp riêng của bài toán sau:

**Bài 1\*.** *Cho số thực $a \ge 17$. Hãy xác định số nghiệm của hệ phương trình (ẩn $x, y$) sau:*
$$\begin{cases} x^2 + y^3 = a & (1) \\ \log_3 x \cdot \log_2 y = 1 & (2) \end{cases} \qquad (I)$$

**Lời giải bài 1\*.** Dễ thấy, nếu $(x ; y)$ là nghiệm của hệ $(I)$ thì $x > 1$, $y > 1$. $\qquad (3)$

Tiếp theo, có thể giải bài toán theo một trong hai cách sau:

- **Cách 1.** Đặt $\log_3 x = t$, $t > 0$ (do $(3)$). Khi đó, $x = 3^t$ và từ phương trình (PT) $(2)$ có $y = 2^{\frac{1}{t}}$. Vì thế, từ PT $(1)$ ta có PT (ẩn $t$) sau:
$$9^t + 8^{\frac{1}{t}} = a. \qquad (4)$$

Dễ thấy số nghiệm của hệ $(I)$ bằng số nghiệm dương của PT $(4)$.

Xét hàm số $f(t) = 9^t + 8^{\frac{1}{t}} - a$ trên $(0 ; +\infty)$. Ta có
$$f'(t) = 9^t \cdot \ln 9 - \frac{8^{\frac{1}{t}} \cdot \ln 8}{t^2}.$$

Trên $(0 ; +\infty)$, $y = 8^{\frac{1}{t}} \cdot \ln 8$ và $y = \dfrac{1}{t^2}$ là các hàm nghịch biến và chỉ nhận giá trị dương. Vì thế, trên khoảng đó, $y = -\dfrac{8^{\frac{1}{t}} \cdot \ln 8}{t^2}$ là hàm đồng biến. Suy ra, $f'(t)$ là hàm đồng biến trên $(0 ; +\infty)$. Hơn nữa, do
$$f'\left(\frac{1}{2}\right) \cdot f'(1) = 18(\ln 9 - \ln 2^{256})(\ln 27 - \ln 16) < 0$$
nên $\exists t_0 \in (0 ; 1)$ sao cho $f'(t_0) = 0$. Do đó, ta có bảng biến thiên của hàm $f(t)$ trên $(0 ; +\infty)$:

| $t$ | $0$ | | $t_0$ | | $1$ | | $+\infty$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $f'(t)$ | | $-$ | $0$ | $+$ | | $+$ | |
| $f(t)$ | $+\infty$ | $\searrow$ | $f(t_0)$ | $\nearrow$ | $f(1)$ | $\nearrow$ | $+\infty$ |

Từ đó, với lưu ý rằng $f(1) = 17 - a \le 0$, suy ra PT $(4)$ có đúng $2$ nghiệm dương. Vì vậy, hệ $(I)$ có tất cả $2$ nghiệm.

- **Cách 2.** Ta có PT $(2) \Leftrightarrow \ln(x^2) \cdot \ln(y^3) = \ln 8 \cdot \ln 9$ $(2')$. Đặt $x^2 = t$, từ PT $(1)$ ta có $y^3 = a - t$. Thế vào $(2')$ ta được PT (ẩn $t$) sau:
$$\ln t \cdot \ln(a - t) = \ln 8 \cdot \ln 9. \qquad (4')$$

Hơn nữa, từ $(3)$ suy ra $1 < t < a - 1$. Do đó, dễ thấy, số nghiệm của hệ $(I)$ chính bằng số nghiệm thuộc khoảng $(1 ; a - 1)$ của PT $(4')$.

Xét hàm số $g(t) = \ln t \cdot \ln(a - t) - \ln 8 \cdot \ln 9$ trên $(1 ; a - 1)$. Ta có
$$g'(t) = \frac{\ln(a - t)}{t} - \frac{\ln t}{a - t}.$$

Trên $(1 ; a - 1)$, $y = \ln(a - t)$ và $y = \dfrac{1}{t}$ là các hàm nghịch biến và chỉ nhận giá trị dương, $y = \ln t$ và $y = \dfrac{1}{a - t}$ là các hàm đồng biến và chỉ nhận giá trị dương. Vì thế, $y = \dfrac{\ln(a - t)}{t}$ và $y = -\dfrac{\ln t}{a - t}$ là các hàm nghịch biến trên $(1 ; a - 1)$. Suy ra $g'(t)$ là hàm nghịch biến trên khoảng đó. Hơn nữa, do $g'\left(\dfrac{a}{2}\right) = 0$ nên ta có bảng biến thiên của hàm $g(t)$ trên $(1 ; a - 1)$:

| $t$ | $1$ | | $\dfrac{a}{2}$ | | $\dfrac{a+1}{2}$ | | $a - 1$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $g'(t)$ | | $+$ | $0$ | $-$ | | $-$ | |
| $g(t)$ | $-\ln 8 \ln 9$ | $\nearrow$ | $g\left(\dfrac{a}{2}\right)$ | $\searrow$ | $g\left(\dfrac{a+1}{2}\right)$ | $\searrow$ | $-\ln 8 \ln 9$ |

Vì $a \ge 17$ nên $\dfrac{a + 1}{2} \ge 9$ và $\dfrac{a - 1}{2} \ge 8$; do đó,
$$g\left(\frac{a + 1}{2}\right) = \ln\left(\frac{a + 1}{2}\right) \cdot \ln\left(\frac{a - 1}{2}\right) - \ln 8 \cdot \ln 9 \ge 0.$$
Vì thế, từ bảng biến thiên trên suy ra PT $(4')$ có đúng $2$ nghiệm thuộc khoảng $(1 ; a - 1)$. Vì vậy, hệ $(I)$ có tất cả $2$ nghiệm.

**Chú ý.**
1. Các kết quả đã được sử dụng để chứng minh tính đơn điệu của các hàm $f'(t)$ và $g'(t)$ ở các lời giải trên nằm trong phạm vi nội dung giảng dạy môn Toán cho học sinh lớp 10 chuyên Toán theo hướng dẫn của Bộ GD&ĐT.
2. Có thể chứng minh hàm $f'(t)$ đồng biến trên $(0 ; +\infty)$ và hàm $g'(t)$ nghịch biến trên $(1 ; a - 1)$ bằng cách xét dấu của $f''(t)$ và $g''(t)$ trên các khoảng đó.
3. Với $a \ge 18$, ta có $g\left(\dfrac{a}{2}\right) > 0$. Vì thế, trong trường hợp này không cần xét giá trị $g\left(\dfrac{a + 1}{2}\right)$.

**Lời bàn 1.2.** Có thể thấy, việc gán cho $a$ các giá trị cụ thể không tạo ra được các cách giải mới (ngoài hai cách đã trình bày trên đây) cho các bài toán cụ thể nhận được. Khi chọn $a = 17$, từ Bài 1\* ta có thể tạo được bài toán khó hơn và đẹp hơn về mặt Toán học so với Bài 1: *"Giải hệ phương trình $(I)$ ứng với $a = 17$"* (Đáp số: $(x ; y) = (3 ; 2)$ và $(x ; y) = (2\sqrt{2} ; \sqrt[3]{9})$). Tiếc rằng bài toán vừa nêu không thể phù hợp cho việc sử dụng làm bài toán thi trong một đề thi gồm 7 câu với thời lượng làm bài là 180 phút!

## Bài 2

*Cho tam giác $ABC$ có góc $\widehat{BEC}$ là góc nhọn, trong đó $E$ là trung điểm của cạnh $AB$. Trên tia $EC$ lấy điểm $M$ sao cho $\widehat{BME} = \widehat{ECA}$. Kí hiệu $\alpha$ là số đo của góc $\widehat{BEC}$, hãy tính tỉ số $\dfrac{MC}{AB}$ theo $\alpha$.*

**Lời bàn 2.1.** Bài đã ra là trường hợp riêng của bài toán sau đây:

**Bài 2\*.** *Cho tam giác $ABC$. Gọi $E$ là trung điểm của cạnh $AB$. Trên tia $EC$ lấy điểm $M$ sao cho $\widehat{BME} = \widehat{ECA}$. Kí hiệu $\alpha$ là số đo của góc $\widehat{BEC}$, hãy tính tỉ số $\dfrac{MC}{AB}$ theo $\alpha$.*

**Lời giải bài 2\*.**
- Dễ thấy nếu $\alpha = 90^\circ$ thì điểm $M$ trùng với điểm $C$. Do đó, trong trường hợp này ta có $\dfrac{MC}{AB} = 0 = \cos\alpha$.
- Xét $\alpha \ne 90^\circ$. Nhận thấy:
  - Nếu $\alpha < 90^\circ$ thì điểm $M$ nằm ngoài đoạn thẳng $EC$ (h. 1). Thật vậy, từ $\alpha < 90^\circ$ dễ dàng suy ra $AC > BC$. Giả sử ngược lại, $M$ thuộc đoạn $EC$. Khi đó, do $M$ không thể trùng $E, C$ nên $M$ phải nằm giữa $E$ và $C$. Do đó $\widehat{ECA} = \widehat{BME} = \widehat{ECB} + \widehat{CBM}$. Suy ra $\widehat{ECA} > \widehat{ECB}$. Vì thế, nếu gọi $D$ là giao của đường phân giác góc $\widehat{ACB}$ và cạnh $AB$ thì $D$ phải nằm giữa $E$ và $A$. Dẫn tới $1 < \dfrac{CA}{CB} = \dfrac{DA}{DB} < 1$, mâu thuẫn.
  - Nếu $90^\circ < \alpha < 180^\circ$ thì điểm $M$ nằm giữa hai điểm $E$ và $C$ (chứng minh tương tự trên) (h. 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/378/figures/fig-06-h1.svg' | relative_url }}" alt="Hình 1 — Trường hợp alpha < 90 độ">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/378/figures/fig-06-h2.svg' | relative_url }}" alt="Hình 2 — Trường hợp 90 độ < alpha < 180 độ">
  <figcaption>Hình 2</figcaption>
</figure>

Tiếp theo, ta có thể giải bài toán theo một trong hai cách sau:

- **Cách 1 (h. 1 và h. 2).** Đặt $\widehat{ECA} = \beta$ và $\widehat{MBC} = \varphi$. Áp dụng định lí sin lần lượt cho các tam giác $ACE$ và $BME$, ta được
$$\frac{AC}{\sin(\pi - \alpha)} = \frac{EA}{\sin\beta} = \frac{EB}{\sin\beta} = \frac{BM}{\sin\alpha}.$$
Suy ra $AC = BM$. Từ đó, áp dụng định lí côsin lần lượt cho các tam giác $BCM$ và $ABC$ ta được
$$\begin{aligned}
MC^2 &= BC^2 + BM^2 - 2BC \cdot BM \cdot \cos\varphi = BC^2 + AC^2 - 2BC \cdot AC \cdot \cos\varphi \\
&= AB^2 + 2BC \cdot AC \cdot (\cos\widehat{ACB} - \cos\varphi) \\
&= AB^2 - 4BC \cdot AC \cdot \sin\frac{\widehat{ACB} + \varphi}{2}\sin\frac{\widehat{ACB} - \varphi}{2}. \qquad (*)
\end{aligned}$$

Ta có:
  - Nếu điểm $M$ nằm giữa hai điểm $E$ và $C$ (h. 2) thì $\dfrac{\widehat{ACB} + \varphi}{2} = \dfrac{\beta + \widehat{ECB} + \varphi}{2} = \beta$ và $\dfrac{\widehat{ACB} - \varphi}{2} = \widehat{ECB}$.
  - Nếu điểm $M$ nằm ngoài đoạn thẳng $EC$ (h. 1) thì $\dfrac{\widehat{ACB} + \varphi}{2} = \widehat{ECB}$ và $\dfrac{\widehat{ACB} - \varphi}{2} = \beta$.

Vì vậy, từ $(*)$ ta có
$$MC^2 = AB^2 - 4(AC \cdot \sin\beta)(BC \cdot \sin\widehat{ECB}) = AB^2 - 4(EA \cdot \sin\alpha)(EB \cdot \sin\alpha) = AB^2(1 - \sin^2\alpha) = AB^2 \cos^2\alpha.$$
Suy ra $\dfrac{MC}{AB} = |\cos\alpha|$.

- **Cách 2.** Gọi $F$ là giao điểm thứ hai (khác $E$) của các đường tròn $(AEC)$ và $(BEM)$. Dễ thấy:
  - Nếu điểm $M$ nằm giữa hai điểm $E$ và $C$ (h. 3) thì $F$ nằm trong phần mặt phẳng giới hạn bởi tia đối của tia $BA$, đoạn thẳng $BM$ và tia $MC$.
  - Nếu điểm $M$ nằm ngoài đoạn thẳng $EC$ (h. 4) thì $F$ nằm trong phần mặt phẳng giới hạn bởi tia đối của tia $AB$, đoạn thẳng $AC$ và tia $CM$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/378/figures/fig-06-h3.svg' | relative_url }}" alt="Hình 3 — Cách 2 khi M giữa E và C">
  <figcaption>Hình 3</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/378/figures/fig-06-h4.svg' | relative_url }}" alt="Hình 4 — Cách 2 khi M ngoài EC">
  <figcaption>Hình 4</figcaption>
</figure>

Từ đó, do bốn điểm $A, E, C, F$ đồng viên (tức cùng nằm trên một đường tròn) và bốn điểm $B, E, F, M$ đồng viên, ta có $\widehat{FCM} = \widehat{FAB}$ và $\widehat{FMC} = \widehat{FBA}$. Do đó $\triangle FCM \backsim \triangle FAB$. Suy ra
$$\frac{MC}{AB} = \frac{FC}{FA}. \qquad (1)$$

Cũng từ sự đồng viên của các bộ bốn điểm nêu trên, ta còn có $\widehat{AFE} = \widehat{ACE} = \widehat{BME} = \widehat{BFE}$. Do đó $\triangle AFB$ cân tại $F$. Suy ra $FE \perp AB$, hay $\widehat{AEF} = 90^\circ$. Dẫn tới $\widehat{FCA} = 90^\circ$. $\qquad (2)$

Từ $(1)$, $(2)$ và do bốn điểm $A, E, C, F$ đồng viên, suy ra
$$\frac{MC}{AB} = \sin\widehat{FAC} = \sin\widehat{FEC}. \qquad (3)$$

Dễ thấy, tùy thuộc vào vị trí tương đối của điểm $M$ đối với hai điểm $E, C$, ta sẽ có $\widehat{FEC} = \alpha - 90^\circ$ hoặc $\widehat{FEC} = 90^\circ - \alpha$. Vì thế, từ $(3)$ ta được $\dfrac{MC}{AB} = |\cos\alpha|$.

Tóm lại, trong mọi trường hợp ($\alpha = 90^\circ$, $\alpha \ne 90^\circ$), ta luôn có $\dfrac{MC}{AB} = |\cos\alpha|$.

**Lời bàn 2.2.** Ở Bài 2, có thể thay giả thiết "góc $\widehat{BEC}$ là góc nhọn" bởi giả thiết "$AC > BC$" (đẹp hơn và "kín đáo" hơn!). Hầu hết các thí sinh giải được bài đã ra đều không có lập luận nào về vị trí tương đối của điểm $M$ đối với các điểm $E, C$; sau khi cân nhắc, Tổ chấm thi đã quyết định châm chước cho các thí sinh về thiếu sót nêu trên.

## Bài 4

*Cho dãy số thực $(x_n)$ được xác định như sau: $x_1 = 0$, $x_2 = 2$ và $x_{n+2} = 2^{-x_n} + \dfrac{1}{2}$ với mọi $n = 1, 2, 3, \dots$. Chứng minh rằng dãy $(x_n)$ có giới hạn hữu hạn khi $n \to +\infty$. Hãy tìm giới hạn đó.*

**Lời giải.** Xét hàm số $f(x) = 2^{-x} + \dfrac{1}{2}$, xác định trên $\mathbb{R}$. Với mỗi $n \in \mathbb{N}^*$, ta có $x_{n+4} = f(x_{n+2}) = f(f(x_n))$, hay $x_{n+4} = g(x_n)$, trong đó $g$ là hàm số xác định trên $\mathbb{R}$ và $g(x) = f(f(x))$, $\forall x \in \mathbb{R}$. $\qquad (1)$

Dễ thấy, hàm số $f$ giảm trên $\mathbb{R}$; do đó, hàm số $g$ tăng trên $\mathbb{R}$. Vì thế từ $(1)$ suy ra: với mỗi $k \in \{1 ; 2 ; 3 ; 4\}$, dãy $(x_{4n+k})$, $n \in \mathbb{N}$, là dãy đơn điệu. Hơn nữa, từ cách xác định dãy $(x_n)$ dễ thấy $0 \le x_n \le 2$, $\forall n \in \mathbb{N}^*$. Do đó, với mỗi $k \in \{1 ; 2 ; 3 ; 4\}$, dãy $(x_{4n+k})$ là dãy hội tụ.

Với mỗi $k \in \{1 ; 2 ; 3 ; 4\}$, đặt $\lim x_{4n+k} = a_k$, ta có $0 \le a_k \le 2$. Hơn nữa, do hàm số $g$ liên tục trên $\mathbb{R}$ nên từ $(1)$ suy ra $g(a_k) = a_k$. $\qquad (2)$

Xét hàm số $h(x) = g(x) - x$ trên $[0 ; 2]$. Ta có
$$h'(x) = 2^{-(f(x) + x)} \cdot (\ln 2)^2 - 1 < 0, \quad \forall x \in [0 ; 2] \quad (\text{do } f(x) + x > 0, \forall x \in [0 ; 2]).$$

Suy ra, hàm số $h$ giảm trên $[0 ; 2]$. Vì thế, sẽ có không quá một điểm $x \in [0 ; 2]$ sao cho $h(x) = 0$, hay $g(x) = x$. Mà $g(1) = 1$ (dễ thấy), nên từ $(2)$ ta được $a_k = 1$, $\forall k \in \{1 ; 2 ; 3 ; 4\}$. Từ đây, vì dãy $(x_n)$ là hợp của bốn dãy con $(x_{4n+k})$ nên $(x_n)$ là dãy hội tụ và $\lim x_n = 1$.

**Lời bàn & Nhận xét về bài làm của thí sinh.** Bài toán trên có thể được coi như một "bài tập SGK" đối với học sinh các lớp chuyên Toán. Vì thế, việc có tới $55{,}83\%$ tổng số thí sinh dự thi không giải được bài toán là một sự kiện đáng quan tâm. Nhiều thí sinh đã gặp lúng túng khi tiến hành khảo sát tính hội tụ thông qua hai dãy con $(x_{2n-1})$ và $(x_{2n})$ thay vì bốn dãy con $(x_{4n+k})$. *(Kì sau đăng tiếp)*
