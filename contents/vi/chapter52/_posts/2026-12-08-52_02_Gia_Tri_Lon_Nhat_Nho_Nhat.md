---
layout: post
title: "Giá trị lớn nhất và giá trị nhỏ nhất của hàm số"
chapter: '52'
order: 2
lang: vi
categories:
- chapter52
lesson_type: required
excerpt: "Phân biệt cực trị (cục bộ) với GTLN/GTNN (toàn cục) và quy trình tìm GTLN, GTNN của hàm số liên tục trên đoạn [a; b]."
---

Đỉnh núi cao nhất trong một dãy đồi nhỏ gọi là **cực đại** (cục bộ), nhưng điểm cao nhất trên toàn bộ một cung đường giới hạn từ điểm $a$ đến điểm $b$ gọi là **giá trị lớn nhất (GTLN)**. Trên một đoạn đóng $[a; b]$, một hàm số liên tục chắc chắn luôn có cả GTLN lẫn GTNN — và ta chỉ cần so sánh giá trị tại hai đầu mút với các điểm $f'(x) = 0$ ở giữa!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nắm vững định nghĩa **giá trị lớn nhất (GTLN)** và **giá trị nhỏ nhất (GTNN)** của hàm số trên một tập $D$;
- thực hiện thành thạo quy trình $3$ bước tìm GTLN, GTNN của hàm số liên tục trên một **đoạn $[a; b]$**;
- tìm GTLN, GTNN trên **khoảng hoặc nửa khoảng** bằng cách lập bảng biến thiên (kết hợp giới hạn tại đầu mút).

</div>

## Bài toán mở đầu

Một chiếc xe chạy thử nghiệm trên đường thẳng trong khoảng thời gian $t \in [0; 4]$ giây với độ cao đường thử (tính theo mét so với mốc chuẩn) cho bởi hàm số $h(t) = t^3 - 3t^2 - 9t + 15$. Người kĩ sư cần biết **điểm cao nhất** và **điểm thấp nhất** mà xe đi qua trong suốt $4$ giây thử nghiệm (kể cả lúc xuất phát $t = 0$ và lúc kết thúc $t = 4$). Liệu điểm cao nhất đó có nhất thiết phải là điểm cực đại, hay có thể nằm ngay tại vạch xuất phát?

**Câu hỏi:** Sự khác biệt bản chất giữa *cực trị* (cục bộ) và *GTLN/GTNN* (toàn cục) là gì, và tại sao trên đoạn đóng $[a; b]$ ta không cần lập bảng biến thiên đầy đủ mà vẫn tìm được ngay GTLN và GTNN?

## Trực giác và Khám phá

Hãy phân biệt hai khái niệm hay bị nhầm lẫn nhất trong giải tích:
- **Cực trị là chuyện "làng xóm" (cục bộ):** Một ngọn đồi cao $50\text{ m}$ vẫn là *cực đại* nếu nó cao hơn vùng đất ngay xung quanh nó, dù cách đó $10\text{ km}$ có ngọn núi cao $1\,000\text{ m}$.
- **GTLN / GTNN là chuyện "toàn quốc" (toàn cục trên $D$):** Số $M$ là GTLN trên tập $D$ khi **không có bất kì điểm nào** trên $D$ vượt qua được $M$ ($f(x) \le M\;\forall x \in D$), và phải có **ít nhất một điểm** $x_0 \in D$ chạm tới $M$ ($f(x_0) = M$).
- **Tại sao đoạn đóng $[a; b]$ rất đặc biệt?** Một hàm số liên tục trên đoạn đóng $[a; b]$ giống như một sợi dây không đứt nối hai điểm đầu $a$ và $b$. Điểm cao nhất của sợi dây chỉ có thể nằm ở **một đỉnh nhô lên ở giữa** (nơi $f'(x) = 0$ hoặc không có đạo hàm) hoặc nằm ngay tại **hai đầu mút $a, b$**! Do đó ta chỉ cần tính giá trị ở hai đầu mút và các điểm dừng bên trong $(a; b)$ rồi đem so sánh trực tiếp.


### Video ngắn: Cực trị cục bộ so với GTLN – GTNN trên đoạn đóng

So sánh trực quan hai đầu mút $a, b$ và các điểm cực trị bên trong để tìm đúng giá trị lớn nhất, nhỏ nhất toàn cục.

<div class="reel-video-card" style="max-width:420px;margin:1.25rem auto;">
  <video controls playsinline preload="metadata" style="width:100%;border-radius:14px;background:#060914;box-shadow:0 10px 30px rgba(0,0,0,0.35);">
    <source src="{{ site.baseurl }}/public/videos/reels/mj-5202-global-extrema.mp4" type="video/mp4">
    <track kind="subtitles" srclang="vi" label="Tiếng Việt" src="{{ site.baseurl }}/public/videos/reels/mj-5202-global-extrema.vtt">
  </video>
</div>

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (GTLN và GTNN của hàm số).** Cho hàm số $y = f(x)$ xác định trên tập hợp $D$:

- Số $M$ gọi là **giá trị lớn nhất (GTLN)** của hàm số trên $D$, kí hiệu $M = \max_D f(x)$, nếu:
  1. $f(x) \le M$ với mọi $x \in D$;
  2. Tồn tại $x_0 \in D$ sao cho $f(x_0) = M$.
- Số $m$ gọi là **giá trị nhỏ nhất (GTNN)** của hàm số trên $D$, kí hiệu $m = \min_D f(x)$, nếu:
  1. $f(x) \ge m$ với mọi $x \in D$;
  2. Tồn tại $x_0 \in D$ sao cho $f(x_0) = m$.
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Tìm $\max_{[a; b]} f(x)$ và $\min_{[a; b]} f(x)$).** Mọi hàm số liên tục trên đoạn $[a; b]$ đều có GTLN và GTNN trên đoạn đó. Để tìm chúng, ta thực hiện $3$ bước:

1. **Bước 1:** Tìm các điểm $x_1, x_2, \dots$ thuộc **khoảng $(a; b)$** mà tại đó $f'(x) = 0$ hoặc $f'(x)$ không xác định.
2. **Bước 2:** Tính các giá trị $f(a)$, $f(b)$ và $f(x_1), f(x_2), \dots$
3. **Bước 3:** Số **lớn nhất** trong các giá trị vừa tính là $\max_{[a; b]} f(x)$; số **nhỏ nhất** là $\min_{[a; b]} f(x)$.
</div>

<div class="textbook-statement" markdown="1">
**Trường hợp trên khoảng $(a; b)$ hoặc nửa khoảng:** Nếu miền $D$ không phải đoạn đóng $[a; b]$ (ví dụ $(0; +\infty)$ hay $(1; 5)$), hàm số **có thể không có** GTLN hoặc GTNN. Khi đó bắt buộc phải **lập bảng biến thiên** trên $D$ (tính cả các giới hạn tại biên) để kết luận chính xác.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý về lỗi sai thường gặp.**

- **Đưa cả nghiệm $f'(x) = 0$ nằm ngoài $(a; b)$ vào so sánh:** Nếu đề bài hỏi trên $[-2; 4]$ mà $f'(x) = 0$ ra nghiệm $x = 5 \notin (-2; 4)$, tuyệt đối phải **loại** $x = 5$ ngay ở Bước 1!
- **Nhầm kết quả tại biên mở của khoảng $(a; b)$:** Ví dụ hàm $y = x$ trên khoảng mở $(0; 2)$ có $0 < y < 2$, nhưng **không có** GTNN bằng $0$ và **không có** GTLN bằng $2$ vì $x$ không bao giờ chạm tới $0$ hay $2$ (không tồn tại $x_0 \in (0; 2)$ để $f(x_0) = 0$ hay $2$).
- **Quên kiểm tra tính liên tục trên $[a; b]$:** Quy tắc 1 chỉ áp dụng khi $f(x)$ liên tục trên cả đoạn $[a; b]$ (ví dụ không áp dụng được cho $y = \dfrac{1}{x}$ trên $[-1; 1]$ vì gián đoạn tại $0$).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Hàm đa thức trên đoạn đóng).** Tìm GTLN và GTNN của hàm số $f(x) = x^3 - 3x^2 - 9x + 5$ trên đoạn $[-2; 4]$.

- Hàm số liên tục trên đoạn $[-2; 4]$.
- Đạo hàm: $f'(x) = 3x^2 - 6x - 9 = 0 \iff x = -1 \in (-2; 4)$ hoặc $x = 3 \in (-2; 4)$.
- Tính giá trị tại hai đầu mút và hai điểm dừng:
  - $f(-2) = (-2)^3 - 3(-2)^2 - 9(-2) + 5 = -8 - 12 + 18 + 5 = 3$;
  - $f(-1) = (-1)^3 - 3(-1)^2 - 9(-1) + 5 = -1 - 3 + 9 + 5 = \mathbf{10}$;
  - $f(3) = 27 - 27 - 27 + 5 = \mathbf{-22}$;
  - $f(4) = 64 - 48 - 36 + 5 = -15$.
- Kết luận: $\max_{[-2; 4]} f(x) = 10$ (đạt tại $x = -1$) và $\min_{[-2; 4]} f(x) = -22$ (đạt tại $x = 3$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Hàm chứa căn thức bằng cách đặt ẩn phụ hoặc đạo hàm trực tiếp).** Tìm GTLN và GTNN của hàm số $y = \sqrt{4 - x^2} + x$ trên tập xác định của nó.

- Điều kiện xác định: $4 - x^2 \ge 0 \iff -2 \le x \le 2$, tức tập xác định là đoạn $D = [-2; 2]$.
- Đạo hàm trên $(-2; 2)$:
  $$y' = \dfrac{-x}{\sqrt{4 - x^2}} + 1 = 0 \iff \sqrt{4 - x^2} = x \iff \begin{cases} x \ge 0 \\ 4 - x^2 = x^2 \end{cases} \iff x = \sqrt{2} \in (-2; 2).$$
- Tính các giá trị:
  - $y(-2) = 0 - 2 = \mathbf{-2}$;
  - $y(2) = 0 + 2 = 2$;
  - $y(\sqrt{2}) = \sqrt{4 - 2} + \sqrt{2} = \mathbf{2\sqrt{2}} \approx 2{,}83$.
- Kết luận: $\max_{[-2; 2]} y = 2\sqrt{2}$ (tại $x = \sqrt{2}$) và $\min_{[-2; 2]} y = -2$ (tại $x = -2$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tìm GTNN trên khoảng mở $(1; +\infty)$).** Tìm giá trị nhỏ nhất của hàm số $y = x + \dfrac{9}{x - 1}$ trên khoảng $(1; +\infty)$.

- Trên $(1; +\infty)$, tính đạo hàm:
  $$y' = 1 - \dfrac{9}{(x - 1)^2} = 0 \iff (x - 1)^2 = 9 \iff x - 1 = 3\text{ (vì } x > 1\text{)} \iff x = 4.$$
- Lập bảng xét dấu $y'$ trên $(1; +\infty)$:
  - Với $1 < x < 4$: $(x - 1)^2 < 9 \implies y' < 0$ (hàm giảm).
  - Với $x > 4$: $(x - 1)^2 > 9 \implies y' > 0$ (hàm tăng).
- Vì $y'$ đổi dấu từ $-$ sang $+$ tại $x = 4$ và chỉ có một điểm dừng duy nhất trên $(1; +\infty)$, nên $\min_{(1; +\infty)} y = y(4) = 4 + \dfrac{9}{3} = 7$.
</div>

## Ứng dụng

Trong **quản lí tồn kho và vận hành doanh nghiệp**, bài toán tìm GTNN trên khoảng $(0; +\infty)$ xuất hiện dưới dạng mô hình **EOQ (Economic Order Quantity — Lượng đặt hàng kinh tế)**:

Giả sử một cửa hàng mỗi năm bán $1\,200$ chiếc máy in, chi phí đặt hàng mỗi lần là $150\,000$ đồng và chi phí lưu kho mỗi chiếc trong năm là $40\,000$ đồng. Nếu mỗi lần nhập $x$ chiếc ($x > 0$), tổng chi phí đặt hàng và lưu kho trong năm (tính theo nghìn đồng) là:

$$C(x) = 150 \cdot \dfrac{1\,200}{x} + 40 \cdot \dfrac{x}{2} = \dfrac{180\,000}{x} + 20x.$$

Tính đạo hàm $C'(x) = -\dfrac{180\,000}{x^2} + 20 = 0 \iff x^2 = 9\,000 \iff x \approx 95$ chiếc. Tại mức nhập $95$ chiếc mỗi đợt, tổng chi phí vận hành kho hàng đạt giá trị nhỏ nhất!

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa GTLN và GTNN của hàm trùng phương trên đoạn]({{ site.baseurl }}/public/images/chapter52/ex_52_02_minmax_quartic.svg)

**Câu 1.** Tìm GTLN và GTNN của hàm số $y = x^4 - 2x^2 + 3$ trên đoạn $[0; 2]$.

<details markdown="1">
<summary>Đáp án</summary>

$y' = 4x^3 - 4x = 0 \iff x = 0$, $x = 1 \in (0; 2)$, hoặc $x = -1 \notin (0; 2)$ (loại).
Tính giá trị: $y(0) = 3$; $y(1) = 2$; $y(2) = 16 - 8 + 3 = 11$.
Vậy $\max_{[0; 2]} y = 11$ (tại $x = 2$) và $\min_{[0; 2]} y = 2$ (tại $x = 1$).

</details>

**Câu 2.** Tìm GTLN và GTNN của hàm số $y = \dfrac{x + 2}{x - 1}$ trên đoạn $[2; 4]$.

<details markdown="1">
<summary>Đáp án</summary>

Hàm số liên tục trên $[2; 4]$. Đạo hàm $y' = \dfrac{-3}{(x - 1)^2} < 0\;\forall x \in [2; 4]$, nên hàm nghịch biến trên $[2; 4]$.
Vậy $\max_{[2; 4]} y = y(2) = 4$ và $\min_{[2; 4]} y = y(4) = \dfrac{6}{3} = 2$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa bẫy GTLN-GTNN trên khoảng mở]({{ site.baseurl }}/public/images/chapter52/ex_52_02_open_interval_trap.svg)

**Câu 3.** Hàm số $y = \dfrac{1}{x}$ có giá trị lớn nhất và nhỏ nhất trên khoảng $(0; 1)$ hay không? Giải thích.

<details markdown="1">
<summary>Đáp án</summary>

**Không có cả GTLN lẫn GTNN** trên $(0; 1)$. Khi $x \to 0^+$ thì $y \to +\infty$ (nên không bị chặn trên, không có GTLN). Khi $x \to 1^-$ thì $y \to 1$, nhưng với mọi $x \in (0; 1)$ ta đều có $\dfrac{1}{x} > 1$ (không tồn tại $x_0 \in (0; 1)$ để $y(x_0) = 1$), nên cũng không có GTNN.

</details>

**Câu 4.** Nếu một hàm số chỉ có **đúng một** điểm cực trị trên khoảng $(a; b)$ và điểm đó là cực tiểu, thì giá trị cực tiểu đó có đồng thời là GTNN của hàm số trên $(a; b)$ không?

<details markdown="1">
<summary>Đáp án</summary>

**Có!** Vì $f(x)$ liên tục trên $(a; b)$ và chỉ có duy nhất một điểm cực tiểu $x_0$ (tức $f$ giảm trên $(a; x_0)$ rồi tăng trên $(x_0; b)$), nên $f(x) \ge f(x_0)$ với mọi $x \in (a; b)$. Do đó $f(x_0) = \min_{(a; b)} f(x)$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Câu 5.** Tìm giá trị nhỏ nhất của hàm số $y = e^x - x$ trên $\mathbb{R}$.

<details markdown="1">
<summary>Đáp án</summary>

$y' = e^x - 1 = 0 \iff x = 0$.
Xét dấu $y'$: $y' < 0$ khi $x < 0$ và $y' > 0$ khi $x > 0$.
Vậy hàm số đạt GTNN trên $\mathbb{R}$ tại $x = 0$: $\min_{\mathbb{R}} y = e^0 - 0 = 1$. *(Từ đó suy ra bất đẳng thức nổi tiếng $e^x \ge 1 + x$ với mọi $x \in \mathbb{R}$!)*

</details>

**Câu 6.** Tìm $m$ để giá trị lớn nhất của hàm số $y = \dfrac{x + m}{x + 1}$ trên đoạn $[1; 2]$ bằng $3$.

<details markdown="1">
<summary>Đáp án</summary>

Hàm số liên tục trên $[1; 2]$ với đạo hàm $y' = \dfrac{1 - m}{(x + 1)^2}$ luôn giữ một dấu cố định (hoặc bằng $0$), nên hàm đơn điệu trên $[1; 2]$. Do đó $\max_{[1; 2]} y$ là số lớn hơn trong hai giá trị $y(1) = \dfrac{1 + m}{2}$ và $y(2) = \dfrac{2 + m}{3}$.
- *Trường hợp 1:* $1 - m \ge 0 \iff m \le 1$ (hàm đồng biến hoặc hằng): $\max = y(2) = \dfrac{2 + m}{3} = 3 \implies m = 7$ (loại vì không thỏa $m \le 1$).
- *Trường hợp 2:* $1 - m < 0 \iff m > 1$ (hàm nghịch biến): $\max = y(1) = \dfrac{1 + m}{2} = 3 \implies m = 5$ (thỏa mãn $m > 1$).
Vậy $m = 5$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Câu 7.** Bạn Bình tìm GTLN của hàm số $f(x) = x^3 - 3x$ trên đoạn $[0; 3]$ như sau: *"Ta có $f'(x) = 3x^2 - 3 = 0 \iff x = \pm 1$. Tính $f(-1) = 2$, $f(1) = -2$, $f(0) = 0$, $f(3) = 18$. Vậy $\min = -2$ và $\max = 18$."* Dù kết quả cuối cùng tình cờ đúng, bạn Bình đã mắc lỗi sai quy trình nào? Lấy ví dụ đoạn $[-0{,}5; 0{,}5]$ để thấy lỗi đó gây sai kết quả.

<details markdown="1">
<summary>Đáp án</summary>

Bạn Bình đã quên loại nghiệm **$x = -1 \notin (0; 3)$**!
Nếu xét trên đoạn $[-0{,}5; 0{,}5]$, cả hai nghiệm $x = \pm 1$ đều nằm ngoài đoạn này. Nếu tính nhầm cả $f(-1) = 2$ vào so sánh, ta sẽ kết luận sai $\max = 2$, trong khi giá trị lớn nhất thực sự trên $[-0{,}5; 0{,}5]$ chỉ là $f(-0{,}5) = 1{,}375$.

</details>

**Câu 8.** So sánh hai phương pháp tìm GTNN của $y = x + \dfrac{4}{x}$ trên $(0; +\infty)$: dùng **bất đẳng thức Cô-si (AM-GM)** và dùng **đạo hàm**. Phương pháp nào tổng quát hơn khi đổi biểu thức thành $y = x + \dfrac{4}{x^2}$?

<details markdown="1">
<summary>Đáp án</summary>

- Với $y = x + \dfrac{4}{x}$, AM-GM rất nhanh ($x + \dfrac{4}{x} \ge 2\sqrt{4} = 4$).
- Nhưng khi đổi sang $y = x + \dfrac{4}{x^2}$, nếu dùng AM-GM phải tách khéo $\dfrac{x}{2} + \dfrac{x}{2} + \dfrac{4}{x^2}$ (khó nghĩ với hàm phức tạp hơn), trong khi **đạo hàm** giải quyết một cách máy móc và tổng quát: $y' = 1 - \dfrac{8}{x^3} = 0 \iff x = 2 \implies y_{\min} = 3$.

</details>

### Bậc 5: Khám phá mở rộng

**Câu 9.** Hãy tìm giá trị lớn nhất và nhỏ nhất của hàm số lượng giác $y = \sin^4 x + \cos^4 x$ trên $\mathbb{R}$ bằng cách đặt ẩn phụ $t = \sin^2 x \in [0; 1]$ hoặc hạ bậc về $\cos 4x$.

**Câu 10.** Định lí Weierstrass phát biểu rằng: *"Mọi hàm số liên tục trên một đoạn đóng $[a; b]$ đều đạt được giá trị lớn nhất và giá trị nhỏ nhất."* Hãy thử nghĩ xem nếu bỏ đi **một** trong hai điều kiện ("liên tục" hoặc "đoạn đóng"), định lí còn đúng nữa không? Lấy một phản ví dụ đơn giản cho mỗi trường hợp!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tìm GTLN và GTNN của hàm số $y = \dfrac{2x - 1}{x + 1}$ trên đoạn $[0; 2]$.

<details>
<summary>Đáp án</summary>

$y' = \dfrac{3}{(x + 1)^2} > 0 \;\forall x \in [0; 2]$ (hàm đồng biến trên $[0; 2]$).
Vậy $\min_{[0; 2]} y = y(0) = -1$ và $\max_{[0; 2]} y = y(2) = \dfrac{3}{3} = 1$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm GTNN của hàm số $y = x + \dfrac{4}{x}$ trên khoảng $(0; +\infty)$.

<details>
<summary>Đáp án</summary>

$y' = 1 - \dfrac{4}{x^2} = 0 \iff x = 2$ (vì $x > 0$).
Bảng biến thiên cho thấy $y'$ đổi dấu từ âm sang dương qua $x = 2$, nên $\min_{(0; +\infty)} y = y(2) = 2 + \dfrac{4}{2} = 4$.

</details>

**Bài tập 3 (Vận dụng).** Tìm giá trị lớn nhất của hàm số $y = x\sqrt{8 - x^2}$ trên tập xác định của nó.

<details>
<summary>Đáp án</summary>

Tập xác định: $D = [-2\sqrt{2}; 2\sqrt{2}]$.
Đạo hàm: $y' = \sqrt{8 - x^2} + x \cdot \dfrac{-x}{\sqrt{8 - x^2}} = \dfrac{8 - 2x^2}{\sqrt{8 - x^2}} = 0 \iff x = \pm 2 \in (-2\sqrt{2}; 2\sqrt{2})$.
Tính các giá trị: $y(\pm 2\sqrt{2}) = 0$, $y(-2) = -4$, $y(2) = 4$. Vậy $\max y = 4$ tại $x = 2$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Trên đoạn $[a; b]$:** Tìm các nghiệm $f'(x) = 0$ (hoặc $f'(x)$ không xác định) nằm **bên trong $(a; b)$**, rồi so sánh trực tiếp $f(a), f(b), f(x_i)$.
- **Trên khoảng / nửa khoảng:** Bắt buộc lập **bảng biến thiên** để kiểm tra xem hàm có đạt cực trị toàn cục hay tiến ra vô cực/biên mở.
</div>
