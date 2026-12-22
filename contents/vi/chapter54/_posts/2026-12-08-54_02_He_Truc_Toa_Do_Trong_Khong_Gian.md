---
layout: post
title: "Hệ trục toạ độ trong không gian Oxyz"
chapter: '54'
order: 2
lang: vi
categories:
- chapter54
lesson_type: required
excerpt: "Hệ trục toạ độ vuông góc Oxyz, ba vector đơn vị i, j, k, cách xác định toạ độ điểm và vector trong không gian."
---

Để xác định vị trí một chiếc flycam đang bay giữa trời, ngoài kinh độ ($x$) và vĩ độ ($y$), ta cần thêm **độ cao** ($z$). Gắn ba trục số đôi một vuông góc $Ox, Oy, Oz$ cắt nhau tại gốc $O(0; 0; 0)$, ta có **hệ trục toạ độ $Oxyz$** biến toàn bộ hình học không gian thành những bộ ba số gọn gàng!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết hệ trục toạ độ $Oxyz$ và ba vector đơn vị $\vec{i}, \vec{j}, \vec{k}$;
- xác định toạ độ của một điểm $M(x; y; z)$ và toạ độ của một vector $\vec{u} = (a; b; c)$;
- tìm **hình chiếu vuông góc** và **điểm đối xứng** của điểm $M(x_0; y_0; z_0)$ lên các trục và các mặt phẳng toạ độ.

</div>

## Bài toán mở đầu

Trong một sân vận động, một chiếc flycam cất cánh từ góc sân (chọn làm gốc $O$), bay sang phải dọc theo đường biên ngang $30\text{ m}$, tiến vào giữa sân $40\text{ m}$ và bay vút lên độ cao $50\text{ m}$.

Ở lớp 10, mặt phẳng toạ độ $Oxy$ chỉ có $2$ chiều nên không thể mô tả độ cao $50\text{ m}$ của flycam. Bằng cách dựng thêm một trục thứ ba $Oz$ vuông góc với cả $Ox$ và $Oy$, ta có thể gán cho vị trí flycam đúng một bộ ba số $(30; 40; 50)$ — mở ra toàn bộ hình học giải tích không gian!

**Câu hỏi:** Hệ trục toạ độ $Oxyz$ được dựng theo quy tắc nào, toạ độ của một điểm hay một vector liên hệ ra sao với quy tắc hình hộp, và làm thế nào tìm nhanh hình chiếu của một điểm lên các trục hoặc mặt phẳng toạ độ?

## Trực giác và Khám phá

Hệ trục $Oxyz$ gồm ba trục số $Ox$ (trục hoành), $Oy$ (trục tung) và $Oz$ (trục cao) đôi một vuông góc với nhau tại gốc $O(0; 0; 0)$. Trên ba trục đó đặt ba **vector đơn vị** $\vec{i}, \vec{j}, \vec{k}$ có độ dài bằng $1$ ($\lvert \vec{i} \rvert = \lvert \vec{j} \rvert = \lvert \vec{k} \rvert = 1$ và đôi một vuông góc).

Nếu xem $\overrightarrow{OM} = x\vec{i} + y\vec{j} + z\vec{k}$, thì theo **quy tắc hình hộp** ở bài trước, $\overrightarrow{OM}$ chính là đường chéo của một hình hộp chữ nhật có ba cạnh nằm trên ba trục toạ độ với độ dài đại số lần lượt là $x, y, z$! Hãy thay đổi các thanh trượt toạ độ $(x; y; z)$ trong mô hình $3$D tương tác dưới đây để quan sát trực quan:

{% include interactive-frame.html path="interactives/chapter54/vector-3d-sum.html" title="Minh hoạ: Quy tắc hình hộp Vectơ trong Oxyz" description="Thay đổi toạ độ (x; y; z) để quan sát vectơ tổng OM trong không gian 3D xoay mượt." height="450px" %}

Từ cấu trúc hình hộp vuông góc này, ta rút ra ngay mẹo ghi nhớ cực nhanh cho $M(x_0; y_0; z_0)$:
- **Hình chiếu vuông góc** lên trục hay mặt phẳng nào thì **giữ nguyên** các thành phần có tên ở đó, các thành phần khuyết cho bằng $0$ (vì bị dẹt xuống mặt phẳng hoặc trục đó).
- **Điểm đối xứng** qua trục hay mặt phẳng nào thì **giữ nguyên** thành phần có tên ở đó, các thành phần khuyết **đổi dấu** (lật sang phía bên kia).

<div class="reel-video-card" style="max-width:420px;margin:1.25rem auto;">
  <video controls playsinline preload="metadata" style="width:100%;border-radius:14px;background:#060914;box-shadow:0 10px 30px rgba(0,0,0,0.35);">
    <source src="{{ site.baseurl }}/public/videos/reels/mj-5402-oxyz-coordinates.mp4" type="video/mp4">
    <track kind="subtitles" srclang="vi" label="Tiếng Việt" src="{{ site.baseurl }}/public/videos/reels/mj-5402-oxyz-coordinates.vtt">
  </video>
</div>

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hệ trục toạ độ $Oxyz$, toạ độ điểm và vector).** Trong không gian, cho hệ trục toạ độ vuông góc $Oxyz$ với ba vector đơn vị $\vec{i}, \vec{j}, \vec{k}$ lần lượt trên $Ox, Oy, Oz$:
- **Toạ độ điểm:** $M$ có toạ độ $(x; y; z)$, viết $M(x; y; z)$, khi và chỉ khi $\overrightarrow{OM} = x\vec{i} + y\vec{j} + z\vec{k}$.
- **Toạ độ vector:** $\vec{u}$ có toạ độ $(a; b; c)$, viết $\vec{u} = (a; b; c)$, khi và chỉ khi $\vec{u} = a\vec{i} + b\vec{j} + c\vec{k}$.
- **Hai vector bằng nhau:** $\vec{u} = \vec{v} \iff (a_1; b_1; c_1) = (a_2; b_2; c_2) \iff \begin{cases} a_1 = a_2, \\ b_1 = b_2, \\ c_1 = c_2. \end{cases}$
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter54/54_02_he_truc_oxyz.svg' | relative_url }}" alt="Hệ trục tọa độ vuông góc Oxyz trong không gian" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-statement" markdown="1">
**Tính chất 1 (Hình chiếu vuông góc và điểm đối xứng của $M(x_0; y_0; z_0)$).**

| Đối tượng | Hình chiếu vuông góc của $M$ | Điểm đối xứng với $M$ |
| :--- | :--- | :--- |
| Gốc toạ độ $O$ | $(0; 0; 0)$ | $(-x_0; -y_0; -z_0)$ |
| Trục $Ox$ | $(x_0; 0; 0)$ | $(x_0; -y_0; -z_0)$ |
| Trục $Oy$ | $(0; y_0; 0)$ | $(-x_0; y_0; -z_0)$ |
| Trục $Oz$ | $(0; 0; z_0)$ | $(-x_0; -y_0; z_0)$ |
| Mặt phẳng $(Oxy)$ | $(x_0; y_0; 0)$ | $(x_0; y_0; -z_0)$ |
| Mặt phẳng $(Oyz)$ | $(0; y_0; z_0)$ | $(-x_0; y_0; z_0)$ |
| Mặt phẳng $(Oxz)$ | $(x_0; 0; z_0)$ | $(x_0; -y_0; z_0)$ |
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp cần tránh.**
1. **Đọc sai thứ tự $\vec{i}, \vec{j}, \vec{k}$:** Nếu đề bài viết đảo thứ tự như $\vec{u} = 2\vec{i} - 3\vec{k} + \vec{j}$, toạ độ đúng là $(2; 1; -3)$ (hệ số của $\vec{j}$ là $1$ đứng ở giữa, $\vec{k}$ là $-3$ đứng cuối), đừng vội viết thành $(2; -3; 1)$!
2. **Nhầm hình chiếu với điểm đối xứng:** Chiếu xuống $(Oxy)$ thì $z$ về $0$ thành $(x_0; y_0; 0)$, còn đối xứng qua $(Oxy)$ thì $z$ đổi dấu thành $(x_0; y_0; -z_0)$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Đọc toạ độ vector và tìm hình chiếu).**
1. Tìm toạ độ của vector $\vec{u} = 2\vec{i} - 3\vec{k} + \vec{j}$.
2. Tìm toạ độ hình chiếu vuông góc của điểm $A(3; -4; 5)$ lên mặt phẳng $(Oxz)$.

*Lời giải.*
1. Sắp xếp lại đúng thứ tự $(\vec{i}, \vec{j}, \vec{k})$: $\vec{u} = 2\vec{i} + 1\vec{j} - 3\vec{k}$, suy ra $\vec{u} = (2; 1; -3)$.
2. Chiếu lên mặt phẳng $(Oxz)$: giữ nguyên hoành độ $x$ và cao độ $z$, cho tung độ $y = 0$, ta được $A'(3; 0; 5)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Hai vector bằng nhau).** Tìm $m, n$ để hai vector $\vec{a} = (m + 1)\vec{i} - 2\vec{j} + 5\vec{k}$ và $\vec{b} = 3\vec{i} + (n - 1)\vec{j} + 5\vec{k}$ bằng nhau.

*Lời giải.*
Ta có $\vec{a} = (m + 1; -2; 5)$ và $\vec{b} = (3; n - 1; 5)$. Để $\vec{a} = \vec{b}$:

$$\begin{cases} m + 1 = 3 \\ -2 = n - 1 \\ 5 = 5 \end{cases} \iff \begin{cases} m = 2, \\ n = -1. \end{cases}$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Hình chiếu và điểm đối xứng tổng hợp).** Cho điểm $M(-1; 4; -2)$. Tìm toạ độ:
1. Hình chiếu vuông góc $H_1$ của $M$ lên trục $Oy$ và $H_2$ của $M$ lên mặt phẳng $(Oyz)$.
2. Điểm $M_1$ đối xứng với $M$ qua gốc $O$ và điểm $M_2$ đối xứng với $M$ qua trục $Ox$.

*Lời giải.*
1. Chiếu lên $Oy$ (giữ $y$): $H_1(0; 4; 0)$. Chiếu lên $(Oyz)$ (giữ $y, z$): $H_2(0; 4; -2)$.
2. Đối xứng qua $O$ (đổi dấu cả $3$): $M_1(1; -4; 2)$. Đối xứng qua $Ox$ (giữ $x$, đổi dấu $y, z$): $M_2(-1; -4; 2)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Gắn hệ trục $Oxyz$ vào hình không gian).** Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình chữ nhật với $AB = 4, AD = 3$, cạnh bên $SA \perp (ABCD)$ và $SA = 6$. Chọn hệ trục $Oxyz$ có gốc $A$, tia $Ax$ trùng tia $AB$, tia $Ay$ trùng tia $AD$, tia $Az$ trùng tia $AS$. Xác định toạ độ của tất cả $5$ đỉnh $A, B, C, D, S$.

*Lời giải.*
- Gốc toạ độ $A(0; 0; 0)$.
- $B \in Ox$ với $AB = 4 \implies B(4; 0; 0)$.
- $D \in Oy$ với $AD = 3 \implies D(0; 3; 0)$.
- Đỉnh $C$ trong mặt phẳng $(Oxy)$ có $\overrightarrow{AC} = \overrightarrow{AB} + \overrightarrow{AD} = 4\vec{i} + 3\vec{j} \implies C(4; 3; 0)$.
- $S \in Oz$ với $AS = 6 \implies S(0; 0; 6)$.
</div>

## Ứng dụng

1. **Lập trình chuyển động máy in 3D và máy cắt CNC.** Đầu phun của máy in $3$D di chuyển trên bàn in $(Oxy)$ và nâng từng lớp theo trục $Oz$. Khi đọc lệnh `G01 X30 Y40 Z15`, bộ điều khiển hiểu rằng đầu phun cần dịch chuyển tới điểm có toạ độ $(30; 40; 15)$ tính theo mm so với góc bàn in $O(0; 0; 0)$.

2. **Thiết kế phòng thông minh và thực tế ảo (VR).** Gắn gốc toạ độ tại một góc tường dưới sàn nhà ($O$), hai mép tường là $Ox, Oy$ và mép tường đứng là $Oz$. Mọi thiết bị như bóng đèn trần $(2{,}5; 3; 2{,}8)$ hay cảm biến gắn tường $(0; 1{,}5; 2)$ đều được định vị chính xác bằng bộ ba số mét, giúp tính toán tự động góc chiếu sáng và vùng phủ sóng.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa hình chiếu vuông góc trong hệ trục Oxyz]({{ site.baseurl }}/public/images/chapter54/ex_54_02_oxyz_proj.svg)

1. Tìm toạ độ của các vector sau:
   a) $\vec{u} = 3\vec{i} - 5\vec{j} + \vec{k}$; $\qquad$ b) $\vec{v} = 4\vec{j} - 2\vec{k}$; $\qquad$ c) $\overrightarrow{ON}$ với $N(-2; 0; 9)$.
2. Cho điểm $P(5; -3; 2)$. Tìm hình chiếu vuông góc của $P$ lên trục $Ox$, mặt phẳng $(Oxy)$ và mặt phẳng $(Oyz)$.

<details markdown="1">
<summary>Đáp án</summary>

1. a) $\vec{u} = (3; -5; 1)$; $\quad$ b) $\vec{v} = (0; 4; -2)$; $\quad$ c) $\overrightarrow{ON} = (-2; 0; 9)$.
2. Lên $Ox$: $(5; 0; 0)$; lên $(Oxy)$: $(5; -3; 0)$; lên $(Oyz)$: $(0; -3; 2)$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa khoảng cách từ điểm đến mặt phẳng và trục tọa độ]({{ site.baseurl }}/public/images/chapter54/ex_54_02_oxyz_dist.svg)

1. Điểm $M(x; y; z)$ nằm trên mặt phẳng $(Oxz)$ khi thành phần nào bằng $0$? Nằm trên trục $Oy$ khi hai thành phần nào bằng $0$?
2. Khoảng cách từ điểm $M(3; -4; 12)$ đến mặt phẳng $(Oxy)$ và đến trục $Oz$ lần lượt bằng bao nhiêu?

<details markdown="1">
<summary>Đáp án</summary>

1. $M \in (Oxz) \iff y = 0$. $M \in Oy \iff x = 0$ và $z = 0$.
2. - Hình chiếu của $M$ lên $(Oxy)$ là $H(3; -4; 0)$, nên khoảng cách đến $(Oxy)$ là $\lvert z_M \rvert = \lvert 12 \rvert = 12$.
   - Hình chiếu của $M$ lên $Oz$ là $K(0; 0; 12)$, nên khoảng cách đến $Oz$ là $\sqrt{3^2 + (-4)^2} = 5$.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $2$, đặt sao cho $A(0; 0; 0)$, $B(2; 0; 0)$, $D(0; 2; 0)$, $A'(0; 0; 2)$. Tìm toạ độ tâm $I$ của mặt đáy $ABCD$ và tâm $O'$ của hình lập phương (trung điểm $AC'$).
2. Chứng minh rằng với mọi điểm $M(x_0; y_0; z_0)$, điểm $M'$ đối xứng với $M$ qua mặt phẳng $(Oyz)$ có toạ độ $(-x_0; y_0; z_0)$ bằng cách dùng định nghĩa trung điểm.

<details markdown="1">
<summary>Đáp án</summary>

1. - $\overrightarrow{AC} = \overrightarrow{AB} + \overrightarrow{AD} = (2; 2; 0) \implies C(2; 2; 0)$. Tâm $I$ là trung điểm $AC$: $I(1; 1; 0)$.
   - $\overrightarrow{AC'} = \overrightarrow{AB} + \overrightarrow{AD} + \overrightarrow{AA'} = (2; 2; 2) \implies C'(2; 2; 2)$. Tâm $O'$ là trung điểm $AC'$: $O'(1; 1; 1)$.
2. Hình chiếu của $M$ lên $(Oyz)$ là $H(0; y_0; z_0)$. Vì $H$ là trung điểm $MM'$, ta có:
   $x_{M'} = 2x_H - x_M = 0 - x_0 = -x_0$; $\;y_{M'} = 2y_0 - y_0 = y_0$; $\;z_{M'} = 2z_0 - z_0 = z_0$. Vậy $M'(-x_0; y_0; z_0)$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

1. Bạn Lan nói: "Nếu chiếu điểm $M(a; b; c)$ lên mặt phẳng $(Oxy)$ được $M_1$, rồi lại chiếu tiếp $M_1$ lên trục $Ox$ được $M_2$, thì $M_2$ chính là hình chiếu trực tiếp của $M$ lên trục $Ox$". Kết luận của bạn Lan đúng hay sai?
2. Khi chọn hệ trục $Oxyz$ gắn vào một hình chóp đều $S.ABCD$ đáy vuông tâm $O$, tại sao các kỹ sư thường chọn gốc là tâm đáy $O$ (với $Oz$ đi qua đỉnh $S$) thay vì chọn gốc là đỉnh $A$ như hình chữ nhật?

<details markdown="1">
<summary>Đáp án</summary>

1. **Đúng!** Chiếu $M(a; b; c)$ lên $(Oxy)$ cho $M_1(a; b; 0)$; chiếu tiếp $M_1$ lên $Ox$ cho $M_2(a; 0; 0)$, trùng khớp hoàn toàn với hình chiếu của $M$ lên $Ox$. (Đây là hệ quả của định lí ba đường vuông góc!).
2. Vì $SO \perp (ABCD)$ và $AC \perp BD$ tại $O$, chọn gốc tại tâm $O$ (trục $Ox, Oy$ trùng hai đường chéo $AC, BD$ và $Oz$ trùng $OS$) giúp tất cả $5$ đỉnh đều nằm ngay trên các trục toạ độ với rất nhiều số $0$ đối xứng, tính toán gọn nhất!

</details>

### Bậc 5: Khám phá mở rộng

1. Nếu ta không dừng lại ở $3$ chiều mà thêm chiều thời gian $t$ tạo thành không-thời gian $4$ chiều $(x; y; z; t)$ (như trong vật lí hiện đại hay hoạt hình $3$D), lúc đó khái niệm "khoảng cách giữa hai sự kiện" sẽ mở rộng như thế nào?
2. Hãy thử tìm quy luật cho **khoảng cách từ điểm $M(x_0; y_0; z_0)$ đến ba trục toạ độ $Ox, Oy, Oz$** bằng một công thức tổng quát duy nhất.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tìm toạ độ của các vector $\vec{a} = -\vec{i} + 4\vec{k}$ và $\overrightarrow{OM}$ biết $M(0; -2; 7)$.

<details>
<summary>Đáp án</summary>

$\vec{a} = (-1; 0; 4)$ (khuyết $\vec{j}$ nên tung độ bằng $0$); $\overrightarrow{OM} = (0; -2; 7)$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm toạ độ điểm $M'$ đối xứng với $M(2; -3; 5)$ qua mặt phẳng $(Oxy)$ và qua trục $Oz$.

<details>
<summary>Đáp án</summary>

- Đối xứng qua $(Oxy)$: giữ $x, y$, đổi dấu $z \implies (2; -3; -5)$.
- Đối xứng qua trục $Oz$: giữ $z$, đổi dấu $x, y \implies (-2; 3; 5)$.

</details>

**Bài tập 3 (Vận dụng).** Một hình hộp chữ nhật $OABC.O'A'B'C'$ đặt vào hệ trục $Oxyz$ sao cho $O(0;0;0)$, $A(3;0;0)$, $C(0;4;0)$, $O'(0;0;5)$. Tìm toạ độ đỉnh $B'$.

<details>
<summary>Đáp án</summary>

Ta có $\overrightarrow{OB'} = \overrightarrow{OA} + \overrightarrow{OC} + \overrightarrow{OO'} = (3; 4; 5)$, nên $B'(3; 4; 5)$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Luôn sắp xếp đúng thứ tự $(\vec{i}; \vec{j}; \vec{k}) \leftrightarrow (x; y; z)$ khi đọc toạ độ.
- **Hình chiếu:** Chiếu lên trục/mặt phẳng nào thì **giữ nguyên** toạ độ cùng tên, thành phần khuyết cho bằng $0$.
- **Điểm đối xứng:** Đối xứng qua trục/mặt phẳng nào thì **giữ nguyên** toạ độ cùng tên, thành phần khuyết **đổi dấu**.
</div>
