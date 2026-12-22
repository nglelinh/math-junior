---
layout: post
title: "Phương trình đường thẳng trong không gian"
chapter: '55'
order: 2
lang: vi
categories:
- chapter55
lesson_type: required
excerpt: "Phương trình tham số và phương trình chính tắc của đường thẳng trong Oxyz, cùng cách xét vị trí tương đối hai đường thẳng."
---

Trong không gian $Oxyz$, một đường thẳng được xác định duy nhất bởi $1$ điểm đi qua và $1$ **vector chỉ phương** $\vec{u} = (a; b; c)$. Nếu gắn thêm biến thời gian $t$ vào công thức chuyển động thẳng đều, ta thu được **phương trình tham số**; còn khi khử $t$ đi (với $a, b, c \neq 0$), ta có **phương trình chính tắc** gọn gàng.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- viết **phương trình tham số** và **phương trình chính tắc** của đường thẳng đi qua $M_0$ có vector chỉ phương $\vec{u} = (a; b; c)$;
- chuyển đổi linh hoạt giữa phương trình tham số và phương trình chính tắc, cũng như lấy điểm trên đường thẳng theo tham số $t$;
- tìm giao điểm của đường thẳng với mặt phẳng và **hình chiếu vuông góc** của một điểm lên đường thẳng;
- xét **vị trí tương đối** giữa hai đường thẳng ($d_1 \parallel d_2$, trùng nhau, cắt nhau hay chéo nhau).

</div>

## Bài toán mở đầu

Trên màn hình radar kiểm soát không lưu, một máy bay bay thẳng đều qua điểm $M_0(1; -2; 3)$ (đơn vị km) và sau mỗi phút vị trí của nó dịch chuyển thêm đúng một vector $\vec{u} = (1; 2; -2)$. Nhờ đó, ở thời điểm $t$ phút bất kì ($t \in \mathbb{R}$), tọa độ máy bay được cập nhật tức thì bằng công thức: $x = 1 + t,\; y = -2 + 2t,\; z = 3 - 2t$.

Nhưng nếu trên bầu trời có thêm một máy bay thứ hai bay theo một đường thẳng khác, làm sao trạm kiểm soát biết hai quỹ đạo bay có **song song**, **cắt nhau** (nguy cơ va chạm!) hay **chéo nhau** (bay lệch độ cao ở hai tầng khác nhau)?

**Câu hỏi:** Hai dạng phương trình (tham số và chính tắc) của đường thẳng trong $Oxyz$ liên hệ với nhau ra sao, và dựa vào vector chỉ phương nào để phân biệt hai đường thẳng cắt nhau với hai đường thẳng chéo nhau?

## Trực giác và Khám phá

Khác với mặt phẳng (được khóa chặt hướng bởi $1$ vector vuông góc), một đường thẳng trong không gian $Oxyz$ lại được dẫn hướng bởi một **vector nằm dọc theo chính nó** gọi là **vector chỉ phương** (VTCP) $\vec{u} = (a; b; c) \neq \vec{0}$:

1. **Ý nghĩa của phương trình tham số:** Xuất phát từ điểm $M_0(x_0; y_0; z_0)$, muốn đi tới mọi điểm $M(x; y; z)$ trên đường thẳng, ta chỉ việc đi $t$ bước dọc theo vector $\vec{u}$: $\overrightarrow{M_0M} = t\vec{u}$. Viết từng tọa độ ra ta có ngay $x = x_0 + at$, $y = y_0 + bt$, $z = z_0 + ct$. Đây cũng là cách **"tham số hóa"** tuyệt vời: mọi điểm trên đường thẳng đều thu gọn về chỉ $1$ ẩn duy nhất $t$!
2. **Ý nghĩa của phương trình chính tắc:** Khi cả $3$ thành phần $a, b, c$ đều khác $0$, rút $t$ từ cả ba phương trình rồi cho bằng nhau, ta được $\dfrac{x - x_0}{a} = \dfrac{y - y_0}{b} = \dfrac{z - z_0}{c}$. (Nếu có một thành phần bằng $0$, chẳng hạn $c = 0$, đường thẳng nằm trong mặt phẳng $z = z_0$ và không viết được dưới dạng phân số chia cho $0$.)
3. **Bốn vị trí tương đối của hai đường thẳng $d_1, d_2$:**
   - Nếu hai VTCP $\vec{u}_1, \vec{u}_2$ **cùng phương**: hai đường thẳng chỉ có thể **trùng nhau** (nếu lấy $1$ điểm của $d_1$ thế vào $d_2$ thấy thỏa mãn) hoặc **song song** (nếu không thỏa mãn).
   - Nếu hai VTCP $\vec{u}_1, \vec{u}_2$ **không cùng phương**: hai đường thẳng chỉ có thể **cắt nhau** (hệ phương trình giao điểm có nghiệm duy nhất $(t; s)$) hoặc **chéo nhau** (hệ vô nghiệm).

<div class="reel-video-card" style="max-width:420px;margin:1.25rem auto;">
  <video controls playsinline preload="metadata" style="width:100%;border-radius:14px;background:#060914;box-shadow:0 10px 30px rgba(0,0,0,0.35);">
    <source src="{{ site.baseurl }}/public/videos/reels/mj-5502-line-equation.mp4" type="video/mp4">
    <track kind="subtitles" srclang="vi" label="Tiếng Việt" src="{{ site.baseurl }}/public/videos/reels/mj-5502-line-equation.vtt">
  </video>
</div>

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phương trình đường thẳng trong $Oxyz$).**
Vector $\vec{u} \neq \vec{0}$ có giá song song hoặc trùng với đường thẳng $\Delta$ gọi là **vector chỉ phương** (VTCP) của $\Delta$. Đường thẳng $\Delta$ đi qua $M_0(x_0; y_0; z_0)$ và có VTCP $\vec{u} = (a; b; c)$:

- **Phương trình tham số:**
  $$\begin{cases} x = x_0 + at \\ y = y_0 + bt \\ z = z_0 + ct \end{cases} \quad (t \in \mathbb{R}).$$
- **Phương trình chính tắc** (khi $a \neq 0, b \neq 0, c \neq 0$):
  $$\dfrac{x - x_0}{a} = \dfrac{y - y_0}{b} = \dfrac{z - z_0}{c}.$$
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter55/55_02_duong_thang_chi_phuong.svg' | relative_url }}" alt="Đường thẳng d với vector chỉ phương u" style="max-width:410px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Xét vị trí tương đối của hai đường thẳng).**
Cho $d_1$ đi qua $M_1$ có VTCP $\vec{u}_1$ và $d_2$ đi qua $M_2$ có VTCP $\vec{u}_2$:
- **Đồng phẳng** (cùng nằm trong một mặt phẳng) $\iff [\vec{u}_1, \vec{u}_2] \cdot \overrightarrow{M_1M_2} = 0$:
  - $\vec{u}_1, \vec{u}_2$ cùng phương và $M_1 \in d_2 \implies d_1 \equiv d_2$ (trùng nhau).
  - $\vec{u}_1, \vec{u}_2$ cùng phương và $M_1 \notin d_2 \implies d_1 \parallel d_2$ (song song).
  - $\vec{u}_1, \vec{u}_2$ không cùng phương và $[\vec{u}_1, \vec{u}_2] \cdot \overrightarrow{M_1M_2} = 0 \implies d_1$ và $d_2$ **cắt nhau**.
- **Chéo nhau** $\iff [\vec{u}_1, \vec{u}_2] \cdot \overrightarrow{M_1M_2} \neq 0$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

- **Đọc ngược dấu điểm đi qua ở phương trình chính tắc:** Đường thẳng $\dfrac{x - 2}{3} = \dfrac{y + 1}{-2} = \dfrac{z}{5}$ đi qua $M(2; -1; 0)$ (đổi dấu số trên tử!), không phải $(-2; 1; 0)$.
- **Chia cho $0$ ở phương trình chính tắc:** Nếu VTCP có một tọa độ bằng $0$, ví dụ $\vec{u} = (1; 0; -2)$, **không** được viết dưới dạng chính tắc $\dfrac{y - y_0}{0}$ trong bài tự luận chuẩn mực mà hãy viết dưới dạng **phương trình tham số**.
- **Đặt trùng tham số $t$ cho cả hai đường thẳng khi tìm giao điểm:** Khi giải hệ tìm giao điểm của $d_1$ và $d_2$, bắt buộc phải dùng hai tham số khác nhau (ví dụ $t$ cho $d_1$ và $s$ cho $d_2$), nếu dùng chung $t$ sẽ làm sót nghiệm!
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Viết phương trình tham số và chính tắc qua $2$ điểm).** Viết phương trình tham số và chính tắc của đường thẳng $AB$ biết $A(1; -2; 3)$ và $B(2; 0; 1)$.

**Lời giải.**
- Vector chỉ phương: $\vec{u} = \overrightarrow{AB} = (2 - 1;\; 0 - (-2);\; 1 - 3) = (1; 2; -2)$.
- Phương trình tham số (chọn điểm đi qua $A$):
  $$\begin{cases} x = 1 + t \\ y = -2 + 2t \\ z = 3 - 2t \end{cases} \quad (t \in \mathbb{R}).$$
- Phương trình chính tắc (vì $1, 2, -2$ đều khác $0$):
  $$\dfrac{x - 1}{1} = \dfrac{y + 2}{2} = \dfrac{z - 3}{-2}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tìm hình chiếu vuông góc của một điểm lên đường thẳng).** Tìm tọa độ hình chiếu vuông góc $H$ của điểm $M(0; 2; 1)$ lên đường thẳng $d: \begin{cases} x = 1 + t \\ y = -1 + 2t \\ z = 2 - t. \end{cases}$

**Lời giải.**
- Vì $H \in d$ nên tọa độ của $H$ có dạng $H(1 + t;\; -1 + 2t;\; 2 - t)$.
- Khi đó $\overrightarrow{MH} = (1 + t;\; 2t - 3;\; 1 - t)$. Đường thẳng $d$ có VTCP $\vec{u} = (1; 2; -1)$.
- Vì $MH \perp d$ nên $\overrightarrow{MH} \cdot \vec{u} = 0$:
  $$1(1 + t) + 2(2t - 3) - 1(1 - t) = 0 \iff 1 + t + 4t - 6 - 1 + t = 0 \iff 6t - 6 = 0 \iff t = 1.$$
- Thay $t = 1$ vào tọa độ $H$, ta được hình chiếu vuông góc $H(2; 1; 1)$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Xét vị trí tương đối hai đường thẳng).** Xét vị trí tương đối giữa hai đường thẳng:
$$d_1: \begin{cases} x = 1 + t \\ y = 2 - t \\ z = 1 + 2t \end{cases} \qquad \text{và} \qquad d_2: \begin{cases} x = 2 + 2s \\ y = 1 + s \\ z = 3 - s. \end{cases}$$

**Lời giải.**
- $d_1$ có VTCP $\vec{u}_1 = (1; -1; 2)$; $\;d_2$ có VTCP $\vec{u}_2 = (2; 1; -1)$. Vì $\dfrac{1}{2} \neq \dfrac{-1}{1}$ nên $\vec{u}_1, \vec{u}_2$ **không cùng phương** ($d_1$ và $d_2$ chỉ có thể cắt nhau hoặc chéo nhau).
- Giải hệ phương trình giao điểm:
  $$\begin{cases} 1 + t = 2 + 2s \\ 2 - t = 1 + s \\ 1 + 2t = 3 - s \end{cases} \iff \begin{cases} t - 2s = 1 \\ -t - s = -1 \\ 2t + s = 2. \end{cases}$$
- Từ hai phương trình đầu cộng vế theo vế: $-3s = 0 \implies s = 0$, suy ra $t = 1$.
- Thử $(t; s) = (1; 0)$ vào phương trình thứ ba: $2(1) + 0 = 2$ (thỏa mãn!).
Vậy $d_1$ và $d_2$ **cắt nhau** tại điểm $I(2; 1; 3)$.
</div>

## Ứng dụng

1. **Chuyển động thẳng đều trong không gian (Hàng không & Robot):** Một cánh tay robot hoặc máy bay không người lái (drone) di chuyển thẳng từ $A(x_0; y_0; z_0)$ với vận tốc không đổi $\vec{v} = (v_x; v_y; v_z)$ có đúng phương trình tham số $x = x_0 + v_x t$, $y = y_0 + v_y t$, $z = z_0 + v_z t$. Thay thời điểm va chạm $t$ vào phương trình mặt phẳng bức tường (như Bài tập 3) giúp phần mềm dự báo chính xác điểm va chạm trước khi xảy ra!
2. **Kĩ thuật dò tia (Ray Tracing) trong đồ họa 3D:** Để tô bóng một vật thể, phần mềm bắn một tia sáng (đường thẳng tham số xuất phát từ camera) và giải phương trình tìm giao điểm với từng mặt phẳng đa giác của vật thể để xác định điểm nào hiện ra trên màn hình.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa đường thẳng qua điểm M₀ có VTCP u và kiểm tra điểm A]({{ site.baseurl }}/public/images/chapter55/ex_55_02_line_param.svg)

1. Chuyển phương trình tham số $d: \begin{cases} x = -3 + 2t \\ y = 1 - 4t \\ z = 5 + t \end{cases}$ sang phương trình chính tắc.

<details markdown="1">
<summary>Đáp án</summary>

Rút $t$ từ ba phương trình (vì $2, -4, 1$ đều khác $0$):
$$\dfrac{x + 3}{2} = \dfrac{y - 1}{-4} = \dfrac{z - 5}{1}.$$

</details>

2. Kiểm tra xem điểm $A(5; -3; 5)$ có thuộc đường thẳng $\Delta: \dfrac{x - 1}{2} = \dfrac{y + 1}{-1} = \dfrac{z - 3}{1}$ hay không.

<details markdown="1">
<summary>Đáp án</summary>

Thay $A(5; -3; 5)$ vào phương trình $\Delta$:
$$\dfrac{5 - 1}{2} = 2; \qquad \dfrac{-3 + 1}{-1} = 2; \qquad \dfrac{5 - 3}{1} = 2.$$
Cả ba tỉ số đều bằng $2$ nên $A \in \Delta$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa trục Oz và đường thẳng qua M(1;2;3) song song trục Ox]({{ site.baseurl }}/public/images/chapter55/ex_55_02_line_axes.svg)

3. Viết phương trình tham số của trục tọa độ $Oz$ và của đường thẳng đi qua $M(1; 2; 3)$ song song với trục $Ox$.

<details markdown="1">
<summary>Đáp án</summary>

- Trục $Oz$ đi qua $O(0; 0; 0)$ và có VTCP $\vec{k} = (0; 0; 1)$: $\begin{cases} x = 0 \\ y = 0 \\ z = t. \end{cases}$
- Đường thẳng qua $M(1; 2; 3)$ song song $Ox$ có VTCP $\vec{i} = (1; 0; 0)$: $\begin{cases} x = 1 + t \\ y = 2 \\ z = 3. \end{cases}$

</details>

4. Xét vị trí tương đối giữa đường thẳng $d: \begin{cases} x = 1 + 2t \\ y = -1 + t \\ z = 2 - t \end{cases}$ và mặt phẳng $(P): x - y + z - 5 = 0$.

<details markdown="1">
<summary>Đáp án</summary>

VTCP của $d$ là $\vec{u} = (2; 1; -1)$; VTPT của $(P)$ là $\vec{n} = (1; -1; 1)$.
Tính $\vec{u} \cdot \vec{n} = 2(1) + 1(-1) + (-1)(1) = 0 \implies d$ **song song hoặc nằm trong** $(P)$.
Thay điểm $M_0(1; -1; 2) \in d$ vào $(P)$: $1 - (-1) + 2 - 5 = -1 \neq 0 \implies M_0 \notin (P)$. Vậy $d \parallel (P)$.

</details>

### Bậc 3: Phân tích và Chứng minh

5. Viết phương trình đường thẳng $\Delta$ là giao tuyến của hai mặt phẳng $(P): x + y - z - 2 = 0$ và $(Q): 2x - y + 3z - 1 = 0$.

<details markdown="1">
<summary>Đáp án</summary>

- Chọn một điểm chung: cho $z = 0$, giải hệ $\begin{cases} x + y = 2 \\ 2x - y = 1 \end{cases} \implies x = 1, y = 1$. Vậy $M_0(1; 1; 0) \in \Delta$.
- VTCP của giao tuyến vuông góc với cả hai VTPT $\vec{n}_P = (1; 1; -1)$ và $\vec{n}_Q = (2; -1; 3)$:
  $$\vec{u} = [\vec{n}_P, \vec{n}_Q] = (3 - 1;\; -2 - 3;\; -1 - 2) = (2; -5; -3).$$
Vậy phương trình tham số của $\Delta$ là $\begin{cases} x = 1 + 2t \\ y = 1 - 5t \\ z = -3t. \end{cases}$

</details>

6. Viết phương trình đường thẳng $d$ đi qua $A(1; 2; -1)$, vuông góc và cắt đường thẳng $\Delta: \dfrac{x - 2}{1} = \dfrac{y}{2} = \dfrac{z + 1}{1}$.

<details markdown="1">
<summary>Đáp án</summary>

Gọi $H$ là giao điểm của $d$ và $\Delta$, khi đó $H(2 + t;\; 2t;\; -1 + t)$ và $\overrightarrow{AH} = (1 + t;\; 2t - 2;\; t)$.
Vì $AH \perp \Delta$ ($\vec{u}_\Delta = (1; 2; 1)$):
$$1(1 + t) + 2(2t - 2) + 1(t) = 0 \iff 6t - 3 = 0 \iff t = \dfrac{1}{2}.$$
Suy ra $\overrightarrow{AH} = \left(\dfrac{3}{2}; -1; \dfrac{1}{2}\right)$, chọn VTCP $\vec{u} = (3; -2; 1)$.
Phương trình tham số của $d$: $\begin{cases} x = 1 + 3k \\ y = 2 - 2k \\ z = -1 + k. \end{cases}$

</details>

### Bậc 4: So sánh và Tư duy phản biện

7. Để kiểm tra hai đường thẳng $d_1, d_2$ (có $\vec{u}_1, \vec{u}_2$ không cùng phương) là **cắt nhau** hay **chéo nhau**, cách 1 là giải hệ phương trình $3$ ẩn $(t, s)$ như Ví dụ 3, còn cách 2 là tính tích hỗn tạp $[\vec{u}_1, \vec{u}_2] \cdot \overrightarrow{M_1M_2}$ xem có bằng $0$ hay không. Cách nào tiện hơn khi đề bài chỉ hỏi vị trí tương đối, và cách nào tiện hơn khi đề bài hỏi luôn tọa độ giao điểm?

<details markdown="1">
<summary>Đáp án</summary>

- Nếu đề bài **chỉ hỏi vị trí tương đối** (cắt hay chéo nhau) hoặc chứa tham số $m$, tính tích hỗn tạp $[\vec{u}_1, \vec{u}_2] \cdot \overrightarrow{M_1M_2}$ rất nhanh gọn (bằng $0$ là cắt, khác $0$ là chéo).
- Nếu đề bài **yêu cầu tìm luôn giao điểm**, giải trực tiếp hệ phương trình $t, s$ vừa kết luận được cắt hay chéo vừa ra ngay giá trị $t, s$ để thế vào tìm tọa độ giao điểm.

</details>

8. Một học sinh tìm khoảng cách từ điểm $M(0; 2; 1)$ đến đường thẳng $d$ (trong Ví dụ 2) bằng cách thay tọa độ $M$ vào phương trình chính tắc của $d$ giống như công thức khoảng cách từ điểm đến mặt phẳng! Theo bạn, có công thức "thay thẳng vào phương trình" như vậy cho đường thẳng trong $Oxyz$ không? Tại sao?

<details markdown="1">
<summary>Đáp án</summary>

**Không có!** Một đường thẳng trong $Oxyz$ không biểu diễn bởi một phương trình bậc nhất duy nhất $Ax + By + Cz + D = 0$ (phương trình đó là của mặt phẳng), nên không thể "thay tọa độ điểm vào một vế" để ra khoảng cách. Muốn tính $d(M, d)$ trong $Oxyz$, hoặc là tìm hình chiếu $H$ rồi tính độ dài $MH$ (như Ví dụ 2), hoặc dùng công thức tích có hướng: $d(M, d) = \dfrac{\lvert [\overrightarrow{M_0M}, \vec{u}] \rvert}{\lvert \vec{u} \rvert}$.

</details>

### Bậc 5: Khám phá mở rộng

9. Quan sát công thức $d(M, d) = \dfrac{\lvert [\overrightarrow{M_0M}, \vec{u}] \rvert}{\lvert \vec{u} \rvert}$ được nhắc tới ở Bài 8: vì độ dài tích có hướng $\lvert [\overrightarrow{M_0M}, \vec{u}] \rvert$ chính là **diện tích hình bình hành** dựng trên hai vector $\overrightarrow{M_0M}$ và $\vec{u}$, hãy giải thích vì sao chia diện tích hình bình hành cho độ dài cạnh đáy $\lvert \vec{u} \rvert$ lại ra đúng khoảng cách từ $M$ đến đường thẳng $d$!

10. Nếu dùng phương trình tham số $x = x_0 + at, y = y_0 + bt, z = z_0 + ct$ để mô phỏng hai máy bay bay thẳng đều trong không gian, tại sao trong thực tế hai đường thẳng **cắt nhau** về mặt hình học chưa chắc hai máy bay đã đâm vào nhau? (Gợi ý: so sánh $t$ và $s$ khi $t$ và $s$ cùng biểu diễn thời gian thực!)

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho đường thẳng $d: \dfrac{x - 2}{3} = \dfrac{y + 1}{-2} = \dfrac{z}{5}$. Chỉ ra một điểm đi qua và một vector chỉ phương của $d$.

<details markdown="1">
<summary>Đáp án</summary>

Đi qua điểm $M(2; -1; 0)$ và có VTCP $\vec{u} = (3; -2; 5)$.

</details>

**Bài tập 2 (Thông hiểu).** Viết phương trình tham số đường thẳng $\Delta$ đi qua $M(1; 0; -2)$ và vuông góc với mặt phẳng $(P): 2x - 3y + z - 4 = 0$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $\Delta \perp (P)$ nên $\Delta$ nhận VTPT của $(P)$ làm VTCP: $\vec{u} = (2; -3; 1)$.
Phương trình tham số: $\begin{cases} x = 1 + 2t \\ y = -3t \\ z = -2 + t. \end{cases}$

</details>

**Bài tập 3 (Vận dụng).** Tìm giao điểm $M$ của đường thẳng $d: \begin{cases} x = 1 + t \\ y = 2 - t \\ z = 3t \end{cases}$ và mặt phẳng $(P): x + 2y + z - 9 = 0$.

<details markdown="1">
<summary>Đáp án</summary>

Thay $x, y, z$ theo $t$ vào $(P)$: $(1 + t) + 2(2 - t) + 3t - 9 = 0 \iff 2t - 4 = 0 \implies t = 2$.
Thay $t = 2$ lại vào $d$, được giao điểm $M(3; 0; 6)$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Đường thẳng qua $M_0(x_0; y_0; z_0)$ có VTCP $\vec{u} = (a; b; c)$ có phương trình tham số $x = x_0 + at,\; y = y_0 + bt,\; z = z_0 + ct$ ($t \in \mathbb{R}$) và phương trình chính tắc $\dfrac{x - x_0}{a} = \dfrac{y - y_0}{b} = \dfrac{z - z_0}{c}$ (khi $abc \neq 0$).
- Muốn tìm giao điểm đường thẳng và mặt phẳng (hoặc hình chiếu của điểm lên đường thẳng), hãy **tham số hóa** tọa độ điểm theo $t$ rồi giải phương trình một ẩn $t$.
- Khi xét hai đường thẳng $d_1, d_2$, luôn dùng **hai tham số khác nhau** ($t$ và $s$) để giải hệ giao điểm.

</div>
