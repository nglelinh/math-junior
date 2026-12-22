---
layout: post
title: "Công thức tính góc trong không gian"
chapter: '55'
order: 3
lang: vi
categories:
- chapter55
lesson_type: required
excerpt: "Công thức toạ độ tính góc giữa hai đường thẳng, góc giữa đường thẳng và mặt phẳng, và góc giữa hai mặt phẳng trong Oxyz."
---

Cả ba bài toán tính góc trong không gian $Oxyz$ — giữa hai đường thẳng, giữa đường thẳng với mặt phẳng, và giữa hai mặt phẳng — đều quy về một công thức tích vô hướng duy nhất của cặp vector đặc trưng ($\vec{u}$ hoặc $\vec{n}$). Chỉ có **một điểm khác biệt duy nhất**: khi ghép VTCP ($\vec{u}$) của đường thẳng với VTPT ($\vec{n}$) của mặt phẳng thì dùng **$\sin$** thay vì **$\cos$**!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- hiểu vì sao góc giữa hai đường thẳng, hai mặt phẳng dùng $\cos$ còn góc giữa đường thẳng và mặt phẳng lại dùng $\sin$;
- áp dụng chính xác ba công thức tính góc trong $Oxyz$ (đều nằm trong $[0^\circ; 90^\circ]$ nhờ dấu giá trị tuyệt đối);
- nhận biết các điều kiện song song, vuông góc thông qua các vector đặc trưng;
- giải các bài toán thực tế về độ dốc đường băng, góc nghiêng mái nhà hoặc chùm tia trong không gian.

</div>

## Bài toán mở đầu

Khi thiết kế một cầu trượt thoát hiểm hoặc một đường cáp treo nối từ đỉnh trạm trên núi xuống thung lũng, kĩ sư có sẵn phương trình đường thẳng của sợi cáp (với VTCP $\vec{u}$) và phương trình mặt phẳng của sườn núi (với VTPT $\vec{n}$). Để bảo đảm an toàn, góc tạo bởi sợi cáp và mặt phẳng sườn núi không được vượt quá một ngưỡng cho phép.

Nếu dựng hình chiếu vuông góc trong không gian 3D bằng hình học cổ điển, bài toán đòi hỏi nhiều bước kẻ phụ phức tạp. Với tọa độ $Oxyz$, chỉ cần $1$ phép tính tích vô hướng giữa $\vec{u}$ và $\vec{n}$ là ra ngay kết quả!

**Câu hỏi:** Tại sao góc giữa hai đường thẳng hay hai mặt phẳng có công thức chứa $\cos$, trong khi góc giữa đường thẳng và mặt phẳng có tử và mẫu y hệt nhưng lại tính ra $\sin$?

## Trực giác và Khám phá

Để không bao giờ nhầm lẫn giữa $\sin$ và $\cos$, hãy nắm vững hai nguyên tắc trực quan sau:

1. **Tại sao luôn có dấu giá trị tuyệt đối $\lvert \cdot \rvert$ ở tử số?**
   Góc giữa hai đường thẳng, giữa hai mặt phẳng, hay giữa đường thẳng và mặt phẳng trong hình học không gian luôn được quy ước là **góc nhọn hoặc góc vuông** (thuộc đoạn $[0^\circ; 90^\circ]$), nên $\cos$ và $\sin$ của chúng **không bao giờ âm**. Trong khi đó, một đường thẳng hay mặt phẳng có tới $2$ vector đặc trưng ngược hướng nhau ($\vec{u}$ và $-\vec{u}$), khiến tích vô hướng có thể âm. Đặt dấu $\lvert \cdot \rvert$ ở tử số giúp loại bỏ hoàn toàn sự phụ thuộc vào chiều chọn vector!
2. **Tại sao đường – đường và mặt – mặt dùng $\cos$, còn đường – mặt dùng $\sin$?**
   - Hai đường thẳng có cặp VTCP $(\vec{u}_1, \vec{u}_2)$ nằm **song song** với hai đường, nên góc giữa hai đường bằng góc (nhọn) giữa hai VTCP $\implies$ dùng $\cos$.
   - Hai mặt phẳng có cặp VTPT $(\vec{n}_1, \vec{n}_2)$ cùng **vuông góc** với hai mặt, khi xoay cả hai đi $90^\circ$ thì góc giữa hai mặt vẫn bằng góc (nhọn) giữa hai VTPT $\implies$ dùng $\cos$.
   - Riêng **đường thẳng $d$ (VTCP $\vec{u}$)** và **mặt phẳng $(P)$ (VTPT $\vec{n}$)**: một vector thì **nằm dọc** theo $d$, một vector lại **đâm vuông góc** vào $(P)$! Góc giữa $\vec{u}$ và $\vec{n}$ và góc $\varphi = (d, (P))$ là **hai góc phụ nhau** (cộng lại bằng $90^\circ$). Vì $\sin\varphi = \cos(90^\circ - \varphi)$, ta thu được ngay công thức **$\sin$**!

<div class="reel-video-card" style="max-width:420px;margin:1.25rem auto;">
  <video controls playsinline preload="metadata" style="width:100%;border-radius:14px;background:#060914;box-shadow:0 10px 30px rgba(0,0,0,0.35);">
    <source src="{{ site.baseurl }}/public/videos/reels/mj-5503-angle-formulas.mp4" type="video/mp4">
    <track kind="subtitles" srclang="vi" label="Tiếng Việt" src="{{ site.baseurl }}/public/videos/reels/mj-5503-angle-formulas.vtt">
  </video>
</div>

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Ba công thức tính góc trong $Oxyz$, mọi góc đều $\in [0^\circ; 90^\circ]$).**

1. **Góc giữa hai đường thẳng** $d_1, d_2$ có VTCP lần lượt là $\vec{u}_1, \vec{u}_2$:
   $$\cos(d_1, d_2) = \lvert \cos(\vec{u}_1, \vec{u}_2) \rvert = \dfrac{\lvert \vec{u}_1 \cdot \vec{u}_2 \rvert}{\lvert \vec{u}_1 \rvert \cdot \lvert \vec{u}_2 \rvert}.$$
2. **Góc giữa hai mặt phẳng** $(P), (Q)$ có VTPT lần lượt là $\vec{n}_1, \vec{n}_2$:
   $$\cos((P), (Q)) = \lvert \cos(\vec{n}_1, \vec{n}_2) \rvert = \dfrac{\lvert \vec{n}_1 \cdot \vec{n}_2 \rvert}{\lvert \vec{n}_1 \rvert \cdot \lvert \vec{n}_2 \rvert}.$$
3. **Góc giữa đường thẳng $d$ (VTCP $\vec{u}$) và mặt phẳng $(P)$ (VTPT $\vec{n}$):**
   $$\sin(d, (P)) = \lvert \cos(\vec{u}, \vec{n}) \rvert = \dfrac{\lvert \vec{u} \cdot \vec{n} \rvert}{\lvert \vec{u} \rvert \cdot \lvert \vec{n} \rvert}.$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

- **Nhầm $\sin$ và $\cos$ ở góc giữa đường thẳng và mặt phẳng:** Đây là lỗi phổ biến nhất! Nhớ mẹo: **cùng loại** (đường–đường hoặc mặt–mặt) dùng **$\cos$**; **khác loại** (đường–mặt) dùng **$\sin$**.
- **Nhầm điều kiện vuông góc giữa đường thẳng và mặt phẳng:**
  - $d_1 \perp d_2 \iff \vec{u}_1 \cdot \vec{u}_2 = 0$; $\quad (P) \perp (Q) \iff \vec{n}_1 \cdot \vec{n}_2 = 0$ (tích vô hướng bằng $0$).
  - Nhưng $d \perp (P) \iff \sin(d, (P)) = 1 \iff \vec{u}$ và $\vec{n}$ **cùng phương** ($\vec{u} = k\vec{n}$), còn khi $\vec{u} \cdot \vec{n} = 0$ thì $d \parallel (P)$ hoặc $d \subset (P)$!
- **Quên trị tuyệt đối ở tử số:** Thiếu $\lvert \cdot \rvert$ có thể ra $\cos\varphi < 0$ dẫn tới góc tù ($120^\circ$ thay vì $60^\circ$).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Góc giữa đường thẳng và mặt phẳng).** Tính góc giữa đường thẳng $d$ có VTCP $\vec{u} = (1; 1; 0)$ và mặt phẳng $(P)$ có VTPT $\vec{n} = (1; 0; 1)$.

**Lời giải.**
Áp dụng công thức $\sin$ cho góc giữa đường thẳng và mặt phẳng:

$$\sin(d, (P)) = \dfrac{\lvert \vec{u} \cdot \vec{n} \rvert}{\lvert \vec{u} \rvert \cdot \lvert \vec{n} \rvert} = \dfrac{\lvert 1 \cdot 1 + 1 \cdot 0 + 0 \cdot 1 \rvert}{\sqrt{1^2 + 1^2 + 0^2}\sqrt{1^2 + 0^2 + 1^2}} = \dfrac{1}{\sqrt{2} \cdot \sqrt{2}} = \dfrac{1}{2}.$$

Vì $(d, (P)) \in [0^\circ; 90^\circ]$ nên suy ra $(d, (P)) = 30^\circ$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Góc giữa hai đường thẳng).** Tính góc giữa hai đường thẳng $d_1: \dfrac{x - 1}{1} = \dfrac{y}{1} = \dfrac{z + 2}{0}$ (hay $\vec{u}_1 = (1; 1; 0)$) và $d_2: \begin{cases} x = 2 + t \\ y = -1 \\ z = 3 + t \end{cases}$ ($\vec{u}_2 = (1; 0; 1)$).

**Lời giải.**
Áp dụng công thức $\cos$ cho góc giữa hai đường thẳng:

$$\cos(d_1, d_2) = \dfrac{\lvert \vec{u}_1 \cdot \vec{u}_2 \rvert}{\lvert \vec{u}_1 \rvert \cdot \lvert \vec{u}_2 \rvert} = \dfrac{\lvert 1 \cdot 1 + 1 \cdot 0 + 0 \cdot 1 \rvert}{\sqrt{2} \cdot \sqrt{2}} = \dfrac{1}{2}.$$

Suy ra góc giữa hai đường thẳng là $(d_1, d_2) = 60^\circ$. *(So sánh với Ví dụ 1: cùng cặp vector $(1; 1; 0)$ và $(1; 0; 1)$, nhưng đường–mặt ra $30^\circ$ còn đường–đường ra $60^\circ$!)*
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Góc giữa hai mặt phẳng).** Tính góc giữa hai mặt phẳng $(P): x + \sqrt{2}y - z + 1 = 0$ và $(Q): x - z + 3 = 0$.

**Lời giải.**
- VTPT của $(P)$ là $\vec{n}_1 = (1; \sqrt{2}; -1)$, có $\lvert \vec{n}_1 \rvert = \sqrt{1 + 2 + 1} = 2$.
- VTPT của $(Q)$ là $\vec{n}_2 = (1; 0; -1)$, có $\lvert \vec{n}_2 \rvert = \sqrt{1 + 0 + 1} = \sqrt{2}$.
- Áp dụng công thức $\cos$:
  $$\cos((P), (Q)) = \dfrac{\lvert 1 \cdot 1 + \sqrt{2} \cdot 0 + (-1)(-1) \rvert}{2 \cdot \sqrt{2}} = \dfrac{2}{2\sqrt{2}} = \dfrac{\sqrt{2}}{2}.$$
Vậy góc giữa $(P)$ và $(Q)$ bằng $45^\circ$.
</div>

## Ứng dụng

1. **Góc tạo bởi đường ống hoặc dây cáp và mặt sàn nghiêng:** Trong xây dựng công trình trên địa hình đồi dốc, mặt sàn $(P): Ax + By + Cz + D = 0$ và trục đường ống có VTCP $\vec{u}$ cho phép tính ngay góc đâm xuyên $\varphi$ qua $\sin\varphi = \dfrac{\lvert \vec{u} \cdot \vec{n} \rvert}{\lvert \vec{u} \rvert \cdot \lvert \vec{n} \rvert}$ để gia công khớp nối đúng góc.
2. **Góc tới của ánh sáng trong đồ họa 3D (Lambertian Shading):** Độ sáng của một bề mặt 3D phụ thuộc vào $\cos$ của góc giữa vector hướng ánh sáng và vector pháp tuyến bề mặt; tích vô hướng càng lớn thì bề mặt nhận được càng nhiều ánh sáng trực diện.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa góc giữa đường thẳng và mặt phẳng dùng công thức sin]({{ site.baseurl }}/public/images/chapter55/ex_55_03_angle_line_plane.svg)

1. Tính góc giữa đường thẳng $d$ có VTCP $\vec{u} = (1; 0; 0)$ và mặt phẳng $(P): x + y + \sqrt{2}z - 3 = 0$.

<details markdown="1">
<summary>Đáp án</summary>

VTPT $\vec{n} = (1; 1; \sqrt{2})$, $\lvert \vec{n} \rvert = \sqrt{1 + 1 + 2} = 2$; $\;\lvert \vec{u} \rvert = 1$.
$\sin(d, (P)) = \dfrac{\lvert 1 \cdot 1 + 0 + 0 \rvert}{1 \cdot 2} = \dfrac{1}{2} \implies (d, (P)) = 30^\circ$.

</details>

2. Tính góc giữa mặt phẳng $(P): 2x - y + 2z - 5 = 0$ và mặt phẳng tọa độ $(Oxy): z = 0$ (làm tròn đến độ).

<details markdown="1">
<summary>Đáp án</summary>

$\vec{n}_P = (2; -1; 2)$ ($\lvert \vec{n}_P \rvert = 3$), $\;\vec{k} = (0; 0; 1)$ ($\lvert \vec{k} \rvert = 1$).
$\cos((P), (Oxy)) = \dfrac{\lvert 2 \rvert}{3 \cdot 1} = \dfrac{2}{3} \implies$ góc $\approx 48^\circ$ (chính xác $48{,}19^\circ$).

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa góc giữa hai mặt phẳng dùng công thức cos giữa hai VTPT]({{ site.baseurl }}/public/images/chapter55/ex_55_03_angle_two_planes.svg)

3. Cho đường thẳng $d$ có VTCP $\vec{u} = (1; -2; 3)$ và mặt phẳng $(P): 2x + y + 0z - 1 = 0$. Đường thẳng $d$ có vuông góc với mặt phẳng $(P)$ không? Góc giữa chúng bằng bao nhiêu?

<details markdown="1">
<summary>Đáp án</summary>

VTPT của $(P)$ là $\vec{n} = (2; 1; 0)$.
Tính $\vec{u} \cdot \vec{n} = 1(2) + (-2)(1) + 3(0) = 0$.
Vì $\vec{u} \cdot \vec{n} = 0$ nên $\sin(d, (P)) = 0 \implies (d, (P)) = 0^\circ$! Nghĩa là $d$ **song song hoặc nằm trong** $(P)$, hoàn toàn không phải vuông góc.

</details>

4. Tìm $m$ để góc giữa hai mặt phẳng $(P): x + y + mz - 1 = 0$ và $(Q): x - y + z + 2 = 0$ bằng $60^\circ$.

<details markdown="1">
<summary>Đáp án</summary>

$\vec{n}_P = (1; 1; m)$, $\vec{n}_Q = (1; -1; 1)$.
$\cos 60^\circ = \dfrac{1}{2} = \dfrac{\lvert 1(1) + 1(-1) + m(1) \rvert}{\sqrt{2 + m^2}\sqrt{3}} = \dfrac{\lvert m \rvert}{\sqrt{3(2 + m^2)}}$.
Bình phương hai vế: $\dfrac{1}{4} = \dfrac{m^2}{6 + 3m^2} \iff 4m^2 = 6 + 3m^2 \iff m^2 = 6 \iff m = \pm\sqrt{6}$.

</details>

### Bậc 3: Phân tích và Chứng minh

5. Trong không gian $Oxyz$, cho hình lập phương $ABCD.A'B'C'D'$ cạnh $1$ đặt tại $A(0; 0; 0)$, $B(1; 0; 0)$, $D(0; 1; 0)$, $A'(0; 0; 1)$. Tính góc giữa đường chéo $AC'$ và mặt phẳng $(ABCD)$ (làm tròn đến độ).

<details markdown="1">
<summary>Đáp án</summary>

- Tọa độ $C'(1; 1; 1) \implies \overrightarrow{AC'} = (1; 1; 1)$ ($\lvert \overrightarrow{AC'} \rvert = \sqrt{3}$).
- Mặt phẳng $(ABCD)$ chính là $(Oxy)$ có VTPT $\vec{k} = (0; 0; 1)$.
- $\sin(AC', (ABCD)) = \dfrac{\lvert 1 \cdot 0 + 1 \cdot 0 + 1 \cdot 1 \rvert}{\sqrt{3} \cdot 1} = \dfrac{1}{\sqrt{3}} \implies$ góc $\approx 35^\circ$ (chính xác $35{,}26^\circ$).

</details>

6. Cho hai mặt phẳng $(P): x + 2y - 2z + 1 = 0$ và $(Q): 2x - y + 2z - 3 = 0$. Viết phương trình đường thẳng $d$ nằm trong $(P)$ đi qua $M(1; 0; 1)$ và vuông góc với giao tuyến của $(P)$ và $(Q)$. (Gợi ý: $d$ vuông góc với cả $\vec{n}_P$ và VTCP giao tuyến $[\vec{n}_P, \vec{n}_Q]$.)

<details markdown="1">
<summary>Đáp án</summary>

- $\vec{n}_P = (1; 2; -2)$, $\;\vec{n}_Q = (2; -1; 2)$.
- VTCP của giao tuyến $\Delta$: $\vec{u}_\Delta = [\vec{n}_P, \vec{n}_Q] = (4 - 2;\; -4 - 2;\; -1 - 4) = (2; -6; -5)$.
- Vì $d \subset (P)$ và $d \perp \Delta$ nên VTCP của $d$ vuông góc với cả $\vec{n}_P$ và $\vec{u}_\Delta$:
  $\vec{u}_d = [\vec{n}_P, \vec{u}_\Delta] = (-10 - 12;\; -4 + 5;\; -6 - 4) = (-22; 1; -10)$.
- Đường thẳng $d$ qua $M(1; 0; 1)$ (kiểm tra $1 + 0 - 2 + 1 = 0 \implies M \in (P)$) có phương trình tham số: $\begin{cases} x = 1 - 22t \\ y = t \\ z = 1 - 10t. \end{cases}$

</details>

### Bậc 4: So sánh và Tư duy phản biện

7. Trong Bài 3, nhiều học sinh thấy $\vec{u} \cdot \vec{n} = 0$ liền vội kết luận $d \perp (P)$ vì quen thuộc quy tắc "tích vô hướng bằng $0$ là vuông góc". Hãy chỉ ra chỗ nhầm lẫn tư duy ở đây và nêu cách kiểm tra để không bao giờ mắc lại lỗi này.

<details markdown="1">
<summary>Đáp án</summary>

Nhầm lẫn xảy ra vì học sinh quên rằng $\vec{n}$ **đã vuông góc sẵn** với mặt phẳng $(P)$! Khi $\vec{u} \cdot \vec{n} = 0$, tức là $\vec{u} \perp \vec{n}$; mà $\vec{n} \perp (P)$, nên $\vec{u}$ phải **song song (hoặc nằm trong)** $(P)$! Mẹo kiểm tra: hãy thử với mặt phẳng $(Oxy)$ có $\vec{n} = (0; 0; 1)$ và trục $Ox$ có $\vec{u} = (1; 0; 0)$ — rõ ràng $\vec{u} \cdot \vec{n} = 0$ nhưng trục $Ox$ nằm trọn trong $(Oxy)$ (góc $0^\circ$).

</details>

8. Khi tính góc giữa hai đường thẳng chéo nhau $d_1, d_2$ trong không gian, tại sao công thức $\cos(d_1, d_2) = \dfrac{\lvert \vec{u}_1 \cdot \vec{u}_2 \rvert}{\lvert \vec{u}_1 \rvert \cdot \lvert \vec{u}_2 \rvert}$ vẫn đúng hệt như khi hai đường thẳng cắt nhau?

<details markdown="1">
<summary>Đáp án</summary>

Theo định nghĩa hình học không gian, góc giữa hai đường thẳng chéo nhau $d_1, d_2$ là góc giữa hai đường thẳng $d_1', d_2'$ cùng đi qua một điểm và lần lượt song song với $d_1, d_2$. Khi tịnh tiến song song, VTCP $\vec{u}_1$ và $\vec{u}_2$ không hề thay đổi, nên công thức tích vô hướng hoàn toàn giống nhau!

</details>

### Bậc 5: Khám phá mở rộng

9. Trong Vật lí và Đồ họa 3D, nếu một tia sáng có VTCP $\vec{u}$ chiếu tới một mặt gương phẳng $(P)$ có VTPT $\vec{n}$, làm thế nào dùng $\vec{u}$ và $\vec{n}$ để tìm được vector chỉ phương $\vec{u}'$ của **tia phản xạ**? (Gợi ý: tách $\vec{u}$ thành thành phần song song và thành phần vuông góc với mặt gương, rồi đảo dấu thành phần vuông góc!)

10. Nếu viết ba công thức tính góc trong không gian thành một bảng nhớ nhanh gồm "Đối tượng 1 – Đối tượng 2 – Vector dùng – Hàm lượng giác", theo bạn có thể mở rộng quy tắc này cho **góc nhị diện** (nằm trong $[0^\circ; 180^\circ]$) không, và khi nào góc nhị diện có thể là góc tù?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính góc giữa hai mặt phẳng $(P): x + y - 1 = 0$ và $(Q): y + z + 2 = 0$.

<details markdown="1">
<summary>Đáp án</summary>

$\vec{n}_P = (1; 1; 0)$, $\vec{n}_Q = (0; 1; 1)$.
$\cos((P), (Q)) = \dfrac{\lvert 0 + 1 + 0 \rvert}{\sqrt{2}\sqrt{2}} = \dfrac{1}{2} \implies$ góc bằng $60^\circ$.

</details>

**Bài tập 2 (Thông hiểu).** Tính góc giữa hai đường thẳng $d_1$ có $\vec{u}_1 = (1; -2; 2)$ và $d_2$ có $\vec{u}_2 = (2; 1; 0)$.

<details markdown="1">
<summary>Đáp án</summary>

$\vec{u}_1 \cdot \vec{u}_2 = 1(2) + (-2)(1) + 2(0) = 0 \implies d_1 \perp d_2$, góc bằng $90^\circ$.

</details>

**Bài tập 3 (Vận dụng).** Đường băng cất cánh của một sân bay nằm dọc theo vector $\vec{u} = (3; 4; 0)$, mặt phẳng sườn núi gần đó có phương trình $x + 2y + 2z - 10 = 0$. Tính $\sin$ của góc tạo bởi đường băng và mặt phẳng sườn núi.

<details markdown="1">
<summary>Đáp án</summary>

$\vec{u} = (3; 4; 0)$ ($\lvert \vec{u} \rvert = 5$); $\vec{n} = (1; 2; 2)$ ($\lvert \vec{n} \rvert = 3$).
$\sin\varphi = \dfrac{\lvert 3 \cdot 1 + 4 \cdot 2 + 0 \cdot 2 \rvert}{5 \cdot 3} = \dfrac{11}{15}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Cùng loại** (đường–đường, mặt–mặt): dùng **$\cos$** của góc giữa cặp VTCP hoặc cặp VTPT.
- **Khác loại** (đường–mặt): dùng **$\sin$** của góc giữa VTCP và VTPT.
- Luôn đặt **giá trị tuyệt đối $\lvert \cdot \rvert$** ở tử số để bảo đảm góc thu được thuộc $[0^\circ; 90^\circ]$.

</div>
