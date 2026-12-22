---
layout: post
title: "Tính đơn điệu và cực trị của hàm số"
chapter: '52'
order: 1
lang: vi
categories:
- chapter52
lesson_type: required
excerpt: "Mối liên hệ giữa dấu đạo hàm f'(x) với khoảng đồng biến, nghịch biến và hai quy tắc tìm điểm cực đại, cực tiểu của hàm số."
---

Một chiếc tàu lượn siêu tốc đang lao lên dốc khi vận tốc theo chiều thẳng đứng mang dấu dương ($f'(x) > 0$), lao xuống dốc khi mang dấu âm ($f'(x) < 0$), và đạt tới đỉnh cao nhất hay đáy sâu nhất đúng tại khoảnh khắc đạo hàm đổi dấu qua $0$! Chỉ cần lập **bảng xét dấu $f'(x)$**, ta nắm gọn hình dáng lên xuống của mọi đồ thị hàm số.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xác định các khoảng **đồng biến**, **nghịch biến** của hàm số dựa vào dấu của đạo hàm $f'(x)$;
- phân biệt chính xác **điểm cực trị của hàm số ($x_0$)**, **giá trị cực trị ($y_{\text{CĐ}}, y_{\text{CT}}$)** và **điểm cực trị của đồ thị ($M(x_0; y_0)$)**;
- tìm cực trị bằng **bảng biến thiên** (dựa vào sự đổi dấu của $f'(x)$) hoặc bằng dấu đạo hàm cấp hai $f''(x_0)$.

</div>

## Bài toán mở đầu

Một công ty theo dõi lợi nhuận tích lũy $P(t)$ (tỉ đồng) theo thời gian $t$ (tháng) kể từ đầu năm. Trên biểu đồ, đường cong $P(t)$ đi lên trong quý I, đạt một đỉnh cục bộ vào cuối tháng 3 rồi đi xuống trong tháng 4, trước khi tạo một đáy cục bộ và tăng trở lại vào cuối quý II. Làm sao người phân tích dữ liệu chỉ cần nhìn vào công thức tốc độ tăng trưởng $P'(t)$ (đạo hàm) mà biết chính xác giai đoạn nào lợi nhuận tăng, giai đoạn nào giảm, và đúng thời điểm nào xảy ra đỉnh hay đáy cục bộ?

**Câu hỏi:** Tại sao dấu của đạo hàm $f'(x)$ lại quyết định chiều đi lên hay đi xuống của đồ thị $f(x)$, và điều kiện $f'(x_0) = 0$ đã đủ để kết luận $x_0$ là điểm cực trị hay chưa?

## Trực giác và Khám phá

Ý nghĩa hình học của đạo hàm $f'(x_0)$ chính là **hệ số góc của tiếp tuyến** với đồ thị tại điểm $x_0$:
- Khi $f'(x) > 0$ trên một khoảng $K$, tiếp tuyến tại mọi điểm đều **hướng lên trên** (dốc dương), kéo đồ thị đi lên từ trái sang phải $\implies$ hàm số **đồng biến** trên $K$.
- Khi $f'(x) < 0$ trên $K$, tiếp tuyến **hướng xuống dưới** (dốc âm) $\implies$ hàm số **nghịch biến** trên $K$.
- **Tại sao $f'(x_0) = 0$ chưa chắc là cực trị?** Hãy tưởng tượng bạn đang lái xe lên dốc, dừng ngang một tích tắc (tiếp tuyến nằm ngang, $f'(x_0) = 0$) rồi lại **tiếp tục leo lên dốc** (như hàm $y = x^3$ tại $x = 0$). Lúc đó điểm dừng không phải đỉnh núi cũng chẳng phải đáy thung lũng! Muốn là **cực trị**, đạo hàm $f'(x)$ bắt buộc phải **đổi dấu** khi đi qua $x_0$ (từ $+$ sang $-$ cho cực đại, hoặc từ $-$ sang $+$ cho cực tiểu).

Hãy quan sát điểm chạy dọc trên đồ thị $f(x) = x^3 - 3x$ (xanh) đồng bộ với đồ thị đạo hàm $f'(x) = 3x^2 - 3$ (vàng) trong hình minh hoạ tương tác dưới đây: mỗi khi $f'(x)$ cắt trục hoành và đổi dấu, $f(x)$ đạt cực đại hoặc cực tiểu!

{% include interactive-frame.html path="interactives/chapter52/function-analyzer.html" title="Minh hoạ: Dấu đạo hàm và cực trị" description="Theo dõi đồng thời f(x) và f'(x) để thấy mối liên hệ giữa dấu đạo hàm và chiều biến thiên." height="450px" %}


### Video ngắn: Tiếp tuyến, quy tắc đổi dấu đạo hàm và cực trị

Quan sát hệ số góc tiếp tuyến đổi dấu qua cực đại, cực tiểu và phản ví dụ $y = x^3$ tại $x = 0$.

<div class="reel-video-card" style="max-width:420px;margin:1.25rem auto;">
  <video controls playsinline preload="metadata" style="width:100%;border-radius:14px;background:#060914;box-shadow:0 10px 30px rgba(0,0,0,0.35);">
    <source src="{{ site.baseurl }}/public/videos/reels/mj-5201-monotonicity-extrema.mp4" type="video/mp4">
    <track kind="subtitles" srclang="vi" label="Tiếng Việt" src="{{ site.baseurl }}/public/videos/reels/mj-5201-monotonicity-extrema.vtt">
  </video>
</div>

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Tính đơn điệu của hàm số).** Cho hàm số $y = f(x)$ có đạo hàm trên khoảng $K$:

- Nếu $f'(x) > 0$ với mọi $x \in K$ thì hàm số **đồng biến** trên $K$.
- Nếu $f'(x) < 0$ với mọi $x \in K$ thì hàm số **nghịch biến** trên $K$.
- **Mở rộng:** Nếu $f'(x) \ge 0$ (hoặc $f'(x) \le 0$) với mọi $x \in K$ và đẳng thức $f'(x) = 0$ chỉ xảy ra tại một số **hữu hạn** điểm trên $K$, thì hàm số vẫn **đồng biến** (hoặc **nghịch biến**) trên $K$.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Cực đại và cực tiểu).** Cho hàm số $y = f(x)$ xác định và liên tục trên khoảng $(a; b)$ (có thể $a = -\infty, b = +\infty$) và điểm $x_0 \in (a; b)$:

- Nếu tồn tại số $h > 0$ sao cho $(x_0 - h; x_0 + h) \subset (a; b)$ và $f(x) < f(x_0)$ với mọi $x \in (x_0 - h; x_0 + h) \setminus \{x_0\}$, thì $x_0$ là **điểm cực đại** của hàm số.
- Nếu $f(x) > f(x_0)$ với mọi $x \in (x_0 - h; x_0 + h) \setminus \{x_0\}$, thì $x_0$ là **điểm cực tiểu** của hàm số.

*(Phân biệt tên gọi: $x_0$ là **điểm cực trị của hàm số**; $f(x_0)$ là **giá trị cực trị**; còn điểm $M(x_0; f(x_0))$ trên mặt phẳng tọa độ là **điểm cực trị của đồ thị hàm số**.)*
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 2 (Hai quy tắc tìm cực trị).**

- **Quy tắc 1 (Dựa vào bảng biến thiên):** Giả sử $f(x)$ liên tục trên $(a; b)$ chứa $x_0$ và có đạo hàm trên $(a; b) \setminus \{x_0\}$:
  - Nếu $f'(x)$ đổi dấu từ **dương sang âm** khi đi qua $x_0$ $\implies x_0$ là **điểm cực đại**.
  - Nếu $f'(x)$ đổi dấu từ **âm sang dương** khi đi qua $x_0$ $\implies x_0$ là **điểm cực tiểu**.
- **Quy tắc 2 (Dựa vào đạo hàm cấp hai):** Giả sử $f(x)$ có đạo hàm cấp hai trong một khoảng chứa $x_0$ và $f'(x_0) = 0$:
  - Nếu $f''(x_0) < 0 \implies x_0$ là **điểm cực đại**.
  - Nếu $f''(x_0) > 0 \implies x_0$ là **điểm cực tiểu**.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý về lỗi sai thường gặp.**

- **Dùng kí hiệu $\cup$ khi kết luận khoảng đồng biến/nghịch biến:** Với hàm số $y = \dfrac{x + 1}{x - 1}$ có $y' = \dfrac{-2}{(x - 1)^2} < 0\;\forall x \neq 1$, phải kết luận hàm số nghịch biến trên **từng khoảng** $(-\infty; 1)$ **và** $(1; +\infty)$. Tuyệt đối không viết nghịch biến trên $(-\infty; 1) \cup (1; +\infty)$ (vì với $x_1 = 0 < x_2 = 2$, ta có $y(0) = -1 < 3 = y(2)$!).
- **Cứ thấy $f'(x_0) = 0$ là kết luận cực trị:** Nếu $f'(x)$ không đổi dấu qua $x_0$ (nghiệm bội chẵn của $f'(x) = 0$), thì $x_0$ **không** phải là điểm cực trị.
- **Nhầm lẫn "điểm cực đại" ($x_0$) với "giá trị cực đại" ($y_{\text{CĐ}}$):** Luôn đọc kĩ đề bài hỏi giá trị $x$, giá trị $y$, hay tọa độ điểm $(x_0; y_0)$ của đồ thị.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Hàm đa thức bậc ba).** Tìm khoảng đồng biến, nghịch biến và cực trị của hàm số $y = x^3 - 3x$.

- Tập xác định: $D = \mathbb{R}$. Đạo hàm: $y' = 3x^2 - 3 = 0 \iff x = -1$ hoặc $x = 1$.
- Xét dấu $y'$ theo quy tắc "trong trái, ngoài cùng": $y' > 0$ trên $(-\infty; -1)$ và $(1; +\infty)$; $y' < 0$ trên $(-1; 1)$.
- Kết luận:
  - Hàm số đồng biến trên các khoảng $(-\infty; -1)$ và $(1; +\infty)$; nghịch biến trên khoảng $(-1; 1)$.
  - Hàm số đạt **cực đại** tại $x = -1$ với $y_{\text{CĐ}} = 2$; đạt **cực tiểu** tại $x = 1$ với $y_{\text{CT}} = -2$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Hàm có nghiệm bội chẵn ở $f'(x) = 0$).** Tìm số điểm cực trị của hàm số $y = x^4 - 4x^3 + 1$.

- Tập xác định: $D = \mathbb{R}$.
- Đạo hàm: $y' = 4x^3 - 12x^2 = 4x^2(x - 3) = 0 \iff x = 0$ (nghiệm kép) hoặc $x = 3$ (nghiệm đơn).
- Xét dấu $y'$:
  - Khi $x < 0$: $x^2 > 0$ và $x - 3 < 0 \implies y' < 0$.
  - Khi $0 < x < 3$: $x^2 > 0$ và $x - 3 < 0 \implies y' < 0$.
  - Khi $x > 3$: $y' > 0$.
- Vì $y'$ **không đổi dấu** qua $x = 0$ (từ $-$ sang $-$) và chỉ đổi dấu từ $-$ sang $+$ qua $x = 3$, nên hàm số chỉ có **đúng $1$ điểm cực tiểu** tại $x = 3$ (với $y_{\text{CT}} = 81 - 108 + 1 = -26$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Hàm phân thức bậc hai trên bậc nhất).** Tìm các khoảng đơn điệu và cực trị của hàm số $y = \dfrac{x^2 + 3}{x + 1}$.

- Tập xác định: $D = \mathbb{R} \setminus \{-1\}$.
- Đạo hàm:
  $$y' = \dfrac{2x(x + 1) - (x^2 + 3)\cdot 1}{(x + 1)^2} = \dfrac{x^2 + 2x - 3}{(x + 1)^2}.$$
- Giải $y' = 0 \iff x^2 + 2x - 3 = 0 \iff x = 1$ hoặc $x = -3$ (cả hai đều khác $-1$).
- Xét dấu tử số $x^2 + 2x - 3$ (vì mẫu $(x + 1)^2 > 0$ trên $D$):
  - $y' > 0$ trên $(-\infty; -3)$ và $(1; +\infty)$ $\implies$ hàm số **đồng biến** trên từng khoảng $(-\infty; -3)$ và $(1; +\infty)$.
  - $y' < 0$ trên $(-3; -1)$ và $(-1; 1)$ $\implies$ hàm số **nghịch biến** trên từng khoảng $(-3; -1)$ và $(-1; 1)$.
- Cực trị: đạt **cực đại** tại $x = -3$ ($y_{\text{CĐ}} = \dfrac{12}{-2} = -6$); đạt **cực tiểu** tại $x = 1$ ($y_{\text{CT}} = \dfrac{4}{2} = 2$).
</div>

## Ứng dụng

Khảo sát dấu đạo hàm để tìm khoảng tăng/giảm và cực trị là công cụ chính trong **kinh tế học và khoa học dữ liệu**:

- **Hàm chi phí biên và lợi nhuận cực đại:** Trong kinh tế học, đạo hàm của hàm lợi nhuận $P(x)$ theo sản lượng $x$ gọi là *lợi nhuận biên* $P'(x)$. Khi $P'(x) > 0$, tăng sản lượng sẽ làm tăng lợi nhuận; khi $P'(x) < 0$, sản xuất thêm sẽ làm giảm lợi nhuận (do chi phí vận hành/tồn kho tăng vọt). Điểm sản lượng tối ưu chính là điểm cực đại thỏa mãn $P'(x_0) = 0$ và $P'(x)$ đổi dấu từ $+$ sang $-$.
- **Thuật toán Gradient Descent trong Trí tuệ nhân tạo (AI):** Để huấn luyện mạng nơ-ron đạt sai số nhỏ nhất, máy tính liên tục tính đạo hàm của hàm mất mát $L(w)$ và cập nhật trọng số $w$ đi **ngược chiều dấu đạo hàm** ($w \leftarrow w - \eta L'(w)$) để trượt xuống đáy cực tiểu!

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa tính đơn điệu và cực trị hàm bậc ba]({{ site.baseurl }}/public/images/chapter52/ex_52_01_cubic_extrema.svg)

**Câu 1.** Tìm các khoảng đồng biến, nghịch biến của hàm số $y = x^3 - 6x^2 + 9x + 2$.

<details markdown="1">
<summary>Đáp án</summary>

$y' = 3x^2 - 12x + 9 = 3(x - 1)(x - 3) = 0 \iff x = 1$ hoặc $x = 3$.
- Đồng biến trên $(-\infty; 1)$ và $(3; +\infty)$.
- Nghịch biến trên $(1; 3)$.

</details>

**Câu 2.** Dùng Quy tắc 2 (đạo hàm cấp hai), tìm các điểm cực trị của hàm số $y = x^3 - 3x^2 - 9x + 1$.

<details markdown="1">
<summary>Đáp án</summary>

$y' = 3x^2 - 6x - 9 = 0 \iff x = -1$ hoặc $x = 3$.
Tính $y'' = 6x - 6$:
- Tại $x = -1$: $y''(-1) = -12 < 0 \implies$ **điểm cực đại** $x = -1$ ($y_{\text{CĐ}} = 6$).
- Tại $x = 3$: $y''(3) = 12 > 0 \implies$ **điểm cực tiểu** $x = 3$ ($y_{\text{CT}} = -26$).

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa quy tắc đạo hàm cấp hai tìm cực trị]({{ site.baseurl }}/public/images/chapter52/ex_52_01_second_deriv.svg)

**Câu 3.** Cho hàm số $y = f(x)$ có đạo hàm $f'(x) = x(x - 1)^2(x + 2)^3$ với mọi $x \in \mathbb{R}$. Hàm số $f(x)$ có bao nhiêu điểm cực trị?

<details markdown="1">
<summary>Đáp án</summary>

Phương trình $f'(x) = 0$ có các nghiệm: $x = 0$ (bội $1$), $x = 1$ (bội $2$, **chẵn**), $x = -2$ (bội $3$, **lẻ**).
Vì $f'(x)$ chỉ đổi dấu qua các nghiệm bội lẻ ($x = -2$ và $x = 0$) và **không đổi dấu** qua nghiệm bội chẵn ($x = 1$), nên hàm số có đúng **$2$ điểm cực trị**.

</details>

**Câu 4.** Phát biểu *"Hàm số $y = \dfrac{2x + 1}{x - 2}$ nghịch biến trên $\mathbb{R} \setminus \{2\}$"* là đúng hay sai? Hãy sửa lại cho chính xác.

<details markdown="1">
<summary>Đáp án</summary>

**Sai!** Tính đơn điệu chỉ được phát biểu trên **từng khoảng** liên tục của tập xác định, không kết luận trên hợp hai khoảng rời nhau. Phải sửa thành: *"Hàm số nghịch biến trên từng khoảng $(-\infty; 2)$ và $(2; +\infty)$."*

</details>

### Bậc 3: Phân tích và Chứng minh

**Câu 5.** Tìm tất cả các giá trị thực của tham số $m$ để hàm số $y = \dfrac{mx + 4}{x + m}$ nghịch biến trên từng khoảng xác định.

<details markdown="1">
<summary>Đáp án</summary>

Tập xác định $D = \mathbb{R} \setminus \{-m\}$. Đạo hàm:
$$y' = \dfrac{m^2 - 4}{(x + m)^2}.$$
Để hàm số nghịch biến trên từng khoảng xác định, điều kiện cần và đủ là $y' < 0\;\forall x \neq -m \iff m^2 - 4 < 0 \iff -2 < m < 2$.

</details>

**Câu 6.** Chứng minh rằng đồ thị hàm số $y = x^3 - 3x^2 + 2$ có $2$ điểm cực trị và viết phương trình đường thẳng đi qua hai điểm cực trị đó.

<details markdown="1">
<summary>Đáp án</summary>

$y' = 3x^2 - 6x = 0 \iff x = 0$ hoặc $x = 2$.
- Tại $x = 0 \implies y = 2$, được điểm cực đại $A(0; 2)$.
- Tại $x = 2 \implies y = 8 - 12 + 2 = -2$, được điểm cực tiểu $B(2; -2)$.
Hệ số góc đường thẳng $AB$: $k = \dfrac{-2 - 2}{2 - 0} = -2$. Phương trình đường thẳng qua $A(0; 2)$ là $y = -2x + 2$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Câu 7.** Bạn An thấy hàm số $y = \lvert x \rvert$ không có đạo hàm tại $x = 0$, nên kết luận: *"Hàm số $y = \lvert x \rvert$ không có cực trị tại $x = 0$."* Nhận xét của bạn An đúng hay sai? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

Nhận xét của bạn An **sai**! Định nghĩa cực trị dựa trên giá trị của hàm số $f(x)$ chứ không bắt buộc hàm phải có đạo hàm tại $x_0$: với mọi $x \neq 0$, ta luôn có $\lvert x \rvert > 0 = \lvert 0 \rvert$. Hơn nữa, $y' = -1 < 0$ khi $x < 0$ và $y' = 1 > 0$ khi $x > 0$ ($y'$ đổi dấu từ $-$ sang $+$ qua $0$), nên $x = 0$ chính là **điểm cực tiểu** của hàm số $y = \lvert x \rvert$!

</details>

**Câu 8.** So sánh Quy tắc 1 (bảng biến thiên) và Quy tắc 2 (đạo hàm cấp hai $f''(x_0)$): khi gặp hàm số $y = x^4$ tại $x_0 = 0$, tại sao Quy tắc 2 không kết luận được mà ta phải quay về Quy tắc 1?

<details markdown="1">
<summary>Đáp án</summary>

Với $y = x^4$, ta có $y' = 4x^3 = 0 \iff x = 0$, và $y'' = 12x^2 \implies y''(0) = 0$. Khi $f''(x_0) = 0$, Quy tắc 2 **không đủ thông tin** để kết luận (với $y = x^4$ thì $0$ là cực tiểu, còn với $y = x^3$ thì $0$ không phải cực trị dù $y''(0) = 0$). Lúc này bắt buộc dùng Quy tắc 1 xét dấu $y' = 4x^3$: đổi dấu từ $-$ sang $+$ qua $0$ $\implies x = 0$ là điểm cực tiểu.

</details>

### Bậc 5: Khám phá mở rộng

**Câu 9.** Hãy tìm điều kiện của tham số $m$ để hàm số bậc ba $y = \dfrac{1}{3}x^3 - mx^2 + (m + 2)x + 1$ có hai điểm cực trị **cùng nằm về bên phải trục tung** ($0 < x_1 < x_2$). (Gợi ý: kết hợp $\Delta' > 0$, tổng $x_1 + x_2 > 0$ và tích $x_1 x_2 > 0$ theo định lí Vi-ét!)

**Câu 10.** Tại sao với một hàm số liên tục, không thể có chuyện hai điểm cực trị liên tiếp lại **cùng là cực đại** (không có điểm cực tiểu nào xen giữa)? Hãy thử giải thích bằng trực giác đồ thị hoặc định lí giá trị trung gian!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tìm khoảng nghịch biến của hàm số $y = -x^3 + 3x^2 + 1$.

<details>
<summary>Đáp án</summary>

$y' = -3x^2 + 6x = 0 \iff x = 0$ hoặc $x = 2$.
Vì $a = -3 < 0$ nên $y' < 0$ ngoài khoảng hai nghiệm: hàm số nghịch biến trên $(-\infty; 0)$ và $(2; +\infty)$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm điểm cực tiểu của hàm số $y = x^4 - 2x^2 + 3$.

<details>
<summary>Đáp án</summary>

$y' = 4x^3 - 4x = 4x(x^2 - 1) = 0 \iff x = -1, x = 0, x = 1$.
Lập bảng xét dấu (đổi dấu `- , + , - , +`): hàm số đạt cực tiểu tại $x = -1$ và $x = 1$ (với $y_{\text{CT}} = 2$).

</details>

**Bài tập 3 (Vận dụng).** Tìm các giá trị của $m$ để hàm số $y = \dfrac{1}{3}x^3 - mx^2 + (m + 2)x + 1$ đồng biến trên $\mathbb{R}$.

<details>
<summary>Đáp án</summary>

$y' = x^2 - 2mx + m + 2$. Hàm số đồng biến trên $\mathbb{R} \iff y' \ge 0\;\forall x \in \mathbb{R}$.
Vì $a = 1 > 0$, điều kiện là $\Delta' \le 0 \iff m^2 - (m + 2) \le 0 \iff m^2 - m - 2 \le 0 \iff -1 \le m \le 2$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Tính đơn điệu:** $f'(x) > 0$ trên $K \implies$ đồng biến; $f'(x) < 0$ trên $K \implies$ nghịch biến (kết luận trên từng khoảng, không dùng $\cup$).
- **Cực trị:** Xảy ra tại điểm mà $f'(x)$ **đổi dấu** (nếu $f'(x_0) = 0$ nhưng không đổi dấu, như $y = x^3$ tại $0$, thì **không phải cực trị**!).
- Có thể dùng $f''(x_0) < 0$ (cực đại) hoặc $f''(x_0) > 0$ (cực tiểu) khi $f'(x_0) = 0$.
</div>
