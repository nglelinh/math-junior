---
layout: post
title: "Phương trình mặt phẳng"
chapter: '55'
order: 1
lang: vi
categories:
- chapter55
lesson_type: required
excerpt: "Vector pháp tuyến, phương trình tổng quát Ax + By + Cz + D = 0, phương trình theo đoạn chắn và khoảng cách từ điểm đến mặt phẳng."
---

Nếu một đường thẳng trong mặt phẳng $Oxy$ được xác định bởi phương trình $Ax + By + C = 0$, thì trong không gian $Oxyz$ ta chỉ việc thêm đúng một biến $z$: **$Ax + By + Cz + D = 0$** mô tả một **mặt phẳng**! Bộ ba hệ số $(A; B; C)$ chính là vector pháp tuyến đâm vuông góc vào mặt phẳng đó, giúp ta xử lí mọi bài toán song song, vuông góc và khoảng cách bằng đại số thuần túy.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nắm được khái niệm **vector pháp tuyến** (VTPT), **cặp vector chỉ phương** của mặt phẳng và cách tìm VTPT bằng tích có hướng;
- viết **phương trình tổng quát của mặt phẳng** $Ax + By + Cz + D = 0$ và **phương trình theo đoạn chắn** $\dfrac{x}{a} + \dfrac{y}{b} + \dfrac{z}{c} = 1$;
- xét **vị trí tương đối** (song song, trùng nhau, cắt nhau, vuông góc) giữa hai mặt phẳng qua hai VTPT;
- tính **khoảng cách từ một điểm đến một mặt phẳng** và khoảng cách giữa hai mặt phẳng song song.

</div>

## Bài toán mở đầu

Trong thiết kế kiến trúc 3D hoặc đồ họa máy tính, một bức tường nghiêng, một mái nhà hay bề mặt một tam giác trong mô hình lưới 3D đều là một phần của **mặt phẳng** trong hệ tọa độ không gian $Oxyz$. Khi người thiết kế muốn gắn một chiếc camera quan sát tại điểm $M_0(x_0; y_0; z_0)$, phần mềm cần tính ngay hai thông số: hướng của bức tường đó đang quay về đâu và khoảng cách ngắn nhất từ camera tới bức tường là bao nhiêu để không bị va chạm.

Nếu dùng thước đo hình học thuần túy trong không gian 3 chiều thì rất khó dựng đường vuông góc. Nhưng chỉ cần một phương trình bậc nhất $Ax + By + Cz + D = 0$, cả hướng của bức tường lẫn khoảng cách tới mọi điểm trong phòng đều tính được trong một dòng!

**Câu hỏi:** Tại sao một mặt phẳng trong không gian $Oxyz$ lại được xác định duy nhất bởi $1$ điểm đi qua và $1$ vector vuông góc với nó, và bộ ba hệ số $(A; B; C)$ trong phương trình mặt phẳng có ý nghĩa hình học gì?

## Trực giác và Khám phá

Hãy tưởng tượng bạn cầm một tấm kính phẳng trong không gian và gắn chặt vào tâm tấm kính một cây đinh thẳng đứng vuông góc với mặt kính — cây đinh đó chính là **vector pháp tuyến** $\vec{n} = (A; B; C)$.
- Khi bạn xoay cây đinh theo hướng nào, tấm kính tự động nghiêng theo hướng vuông góc với cây đinh đó. Nhưng vì có vô số tấm kính song song cùng vuông góc với cây đinh, ta cần thêm **một điểm cố định** $M_0(x_0; y_0; z_0)$ để "ghim" duy nhất một tấm kính!
- Một điểm $M(x; y; z)$ bất kì nằm trên mặt kính khi và chỉ khi mũi tên $\overrightarrow{M_0M} = (x - x_0; y - y_0; z - z_0)$ nằm gọn trên mặt kính, tức là **vuông góc** với cây đinh $\vec{n}$. Điều kiện vuông góc $\vec{n} \cdot \overrightarrow{M_0M} = 0$ ngay lập tức sinh ra phương trình:
  $$A(x - x_0) + B(y - y_0) + C(z - z_0) = 0.$$
- Nếu đề bài không cho sẵn cây đinh $\vec{n}$ mà cho **hai vector chỉ phương** $\vec{u}, \vec{v}$ không cùng phương nằm trên mặt phẳng (ví dụ $\overrightarrow{AB}$ và $\overrightarrow{AC}$ khi biết $3$ điểm $A, B, C$), ta dùng **tích có hướng** $\vec{n} = [\vec{u}, \vec{v}]$ để dựng ngay một vector vuông góc với cả hai!

<div class="reel-video-card" style="max-width:420px;margin:1.25rem auto;">
  <video controls playsinline preload="metadata" style="width:100%;border-radius:14px;background:#060914;box-shadow:0 10px 30px rgba(0,0,0,0.35);">
    <source src="{{ site.baseurl }}/public/videos/reels/mj-5501-plane-equation.mp4" type="video/mp4">
    <track kind="subtitles" srclang="vi" label="Tiếng Việt" src="{{ site.baseurl }}/public/videos/reels/mj-5501-plane-equation.vtt">
  </video>
</div>

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Vector pháp tuyến và phương trình tổng quát mặt phẳng).**
- Vector $\vec{n} \neq \vec{0}$ có giá vuông góc với mặt phẳng $(P)$ gọi là **vector pháp tuyến** (VTPT) của $(P)$.
- Mặt phẳng $(P)$ đi qua $M_0(x_0; y_0; z_0)$ và nhận $\vec{n} = (A; B; C) \neq \vec{0}$ làm VTPT có **phương trình tổng quát**:
  $$A(x - x_0) + B(y - y_0) + C(z - z_0) = 0 \iff Ax + By + Cz + D = 0$$
  (với $D = -Ax_0 - By_0 - Cz_0$ và $A^2 + B^2 + C^2 > 0$).
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter55/55_01_mat_phang_phap_tuyen.svg' | relative_url }}" alt="Mặt phẳng P với vector pháp tuyến n" style="max-width:410px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

- **Phương trình mặt phẳng theo đoạn chắn:** Mặt phẳng đi qua ba điểm trên ba trục tọa độ $A(a; 0; 0)$, $B(0; b; 0)$, $C(0; 0; c)$ (với $a, b, c \neq 0$) có phương trình:
  $$\dfrac{x}{a} + \dfrac{y}{b} + \dfrac{z}{c} = 1.$$
- **Vị trí tương đối của hai mặt phẳng** $(P_1): A_1x + B_1y + C_1z + D_1 = 0$ (VTPT $\vec{n}_1$) và $(P_2): A_2x + B_2y + C_2z + D_2 = 0$ (VTPT $\vec{n}_2$):
  - $(P_1) \parallel (P_2) \iff \vec{n}_1 = k\vec{n}_2$ và $D_1 \neq kD_2$.
  - $(P_1) \equiv (P_2) \iff \vec{n}_1 = k\vec{n}_2$ và $D_1 = kD_2$.
  - $(P_1) \perp (P_2) \iff \vec{n}_1 \cdot \vec{n}_2 = 0 \iff A_1A_2 + B_1B_2 + C_1C_2 = 0$.

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Khoảng cách từ điểm đến mặt phẳng).**
Khoảng cách từ điểm $M_0(x_0; y_0; z_0)$ đến mặt phẳng $(P): Ax + By + Cz + D = 0$ được tính bởi công thức:

$$d(M_0, (P)) = \dfrac{\lvert A x_0 + B y_0 + C z_0 + D \rvert}{\sqrt{A^2 + B^2 + C^2}}.$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

- **Đọc thiếu hệ số $0$ trong VTPT:** Với mặt phẳng $(P): 2x - 5z + 1 = 0$ (khuyết biến $y$), VTPT là $\vec{n} = (2; 0; -5)$, không phải $(2; -5; 1)$!
- **Quên dấu giá trị tuyệt đối hoặc nhầm mẫu số ở công thức khoảng cách:** Tử số phải có $\lvert \dots \rvert$ để khoảng cách luôn không âm; mẫu số là độ dài VTPT $\sqrt{A^2 + B^2 + C^2}$, **không** chứa $D$ và **không** chứa tọa độ $x_0, y_0, z_0$.
- **Quên điều kiện $D_1 \neq kD_2$ khi kết luận song song:** Hai mặt phẳng có VTPT tỉ lệ có thể **trùng nhau** nếu không kiểm tra hệ số tự do $D$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Mặt phẳng song song và khoảng cách).** Viết phương trình mặt phẳng $(P)$ đi qua $M(1; -2; 3)$ và song song với $(Q): 2x - y + 2z - 5 = 0$, sau đó tính $d(O, (P))$.

**Lời giải.**
- Vì $(P) \parallel (Q)$ nên $(P)$ nhận VTPT của $(Q)$ là $\vec{n} = (2; -1; 2)$ làm VTPT:
  $$2(x - 1) - 1(y + 2) + 2(z - 3) = 0 \iff 2x - y + 2z - 10 = 0.$$
  (Vì $-10 \neq -5$ nên $(P)$ thực sự song song, không trùng $(Q)$.)
- Khoảng cách từ gốc tọa độ $O(0; 0; 0)$ đến $(P)$:
  $$d(O, (P)) = \dfrac{\lvert 2 \cdot 0 - 1 \cdot 0 + 2 \cdot 0 - 10 \rvert}{\sqrt{2^2 + (-1)^2 + 2^2}} = \dfrac{10}{\sqrt{9}} = \dfrac{10}{3}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Viết phương trình mặt phẳng đi qua $3$ điểm bằng tích có hướng).** Viết phương trình mặt phẳng $(ABC)$ biết $A(1; 0; -1)$, $B(2; 1; 0)$, $C(0; 2; 1)$.

**Lời giải.**
- Tính hai vector chỉ phương: $\overrightarrow{AB} = (1; 1; 1)$, $\;\overrightarrow{AC} = (-1; 2; 2)$.
- Tính tích có hướng để tìm VTPT:
  $$\vec{n} = [\overrightarrow{AB}, \overrightarrow{AC}] = \left(\begin{vmatrix} 1 & 1 \\ 2 & 2 \end{vmatrix};\; \begin{vmatrix} 1 & 1 \\ 2 & -1 \end{vmatrix};\; \begin{vmatrix} 1 & 1 \\ -1 & 2 \end{vmatrix}\right) = (0; -3; 3).$$
- Rút gọn chọn $\vec{n}_0 = (0; 1; -1)$. Mặt phẳng đi qua $A(1; 0; -1)$ có phương trình:
  $$0(x - 1) + 1(y - 0) - 1(z + 1) = 0 \iff y - z - 1 = 0.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Khoảng cách giữa hai mặt phẳng song song).** Tính khoảng cách giữa hai mặt phẳng song song $(P): 2x - 2y + z - 3 = 0$ và $(Q): 2x - 2y + z + 6 = 0$.

**Lời giải.**
- Chọn một điểm bất kì trên $(P)$: cho $x = 0, y = 0 \implies z = 3$, ta được $M(0; 0; 3) \in (P)$.
- Khoảng cách giữa $(P)$ và $(Q)$ chính là $d(M, (Q))$:
  $$d((P), (Q)) = d(M, (Q)) = \dfrac{\lvert 2 \cdot 0 - 2 \cdot 0 + 1 \cdot 3 + 6 \rvert}{\sqrt{2^2 + (-2)^2 + 1^2}} = \dfrac{9}{3} = 3.$$
</div>

## Ứng dụng

1. **Đồ họa 3D và kiểm tra va chạm (Back-face culling & Collision):** Trong game 3D, mỗi mặt đa giác của bức tường có một vector pháp tuyến $\vec{n}$ hướng ra ngoài. Khi nhân vật hoặc tia sáng ở điểm $M_0$, máy tính thay tọa độ $M_0$ vào biểu thức $Ax_0 + By_0 + Cz_0 + D$: dấu của biểu thức cho biết nhân vật đang đứng **phía trước hay phía sau** bức tường, còn trị tuyệt đối chia $\lvert \vec{n} \rvert$ cho biết ngay khoảng cách tới tường!
2. **Thiết kế mái nghiêng và tấm pin năng lượng mặt trời:** Phương trình mặt phẳng $Ax + By + Cz + D = 0$ mô tả bề mặt mái nhà trong bản vẽ CAD; từ khoảng cách $d(M_0, (P))$, kĩ sư tính được chiều cao giá đỡ tối thiểu cần thiết từ điểm neo $M_0$ đến mặt mái.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa mặt phẳng qua điểm A có vectơ pháp tuyến n và khoảng cách từ M]({{ site.baseurl }}/public/images/chapter55/ex_55_01_plane_normal.svg)

1. Viết phương trình mặt phẳng $(P)$ đi qua $A(2; -1; 4)$ và nhận $\vec{n} = (1; 3; -2)$ làm vector pháp tuyến.

<details markdown="1">
<summary>Đáp án</summary>

$$1(x - 2) + 3(y + 1) - 2(z - 4) = 0 \iff x + 3y - 2z + 9 = 0.$$

</details>

2. Tính khoảng cách từ điểm $M(2; -1; 3)$ đến mặt phẳng $(P): 2x - 2y + z - 1 = 0$.

<details markdown="1">
<summary>Đáp án</summary>

$$d(M, (P)) = \dfrac{\lvert 2(2) - 2(-1) + 3 - 1 \rvert}{\sqrt{2^2 + (-2)^2 + 1^2}} = \dfrac{\lvert 4 + 2 + 3 - 1 \rvert}{3} = \dfrac{8}{3}.$$

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa mặt phẳng tọa độ (Oxy) và mặt phẳng song song qua M(1;2;3)]({{ site.baseurl }}/public/images/chapter55/ex_55_01_coord_planes.svg)

3. Chỉ ra phương trình của các mặt phẳng tọa độ $(Oxy)$, $(Oyz)$, $(Oxz)$ và mặt phẳng đi qua $M(1; 2; 3)$ song song với $(Oxy)$.

<details markdown="1">
<summary>Đáp án</summary>

- Mặt phẳng $(Oxy)$: $z = 0$ (VTPT $\vec{k} = (0; 0; 1)$).
- Mặt phẳng $(Oyz)$: $x = 0$; $\;$Mặt phẳng $(Oxz)$: $y = 0$.
- Mặt phẳng qua $M(1; 2; 3)$ song song với $(Oxy)$ có phương trình $z - 3 = 0$ (hay $z = 3$).

</details>

4. Tìm giá trị của $m$ để hai mặt phẳng $(P): 2x + my - 4z + 1 = 0$ và $(Q): x - 2y + 2z - 3 = 0$ vuông góc với nhau.

<details markdown="1">
<summary>Đáp án</summary>

Hai mặt phẳng vuông góc khi $\vec{n}_P \cdot \vec{n}_Q = 0$:
$$2 \cdot 1 + m \cdot (-2) + (-4) \cdot 2 = 0 \iff 2 - 2m - 8 = 0 \iff -2m = 6 \iff m = -3.$$

</details>

### Bậc 3: Phân tích và Chứng minh

5. Viết phương trình mặt phẳng $(P)$ đi qua $A(1; 1; -1)$, $B(2; 0; 1)$ và vuông góc với mặt phẳng $(Q): x - y + 2z + 3 = 0$.

<details markdown="1">
<summary>Đáp án</summary>

Mặt phẳng $(P)$ có hai vector chỉ phương là $\overrightarrow{AB} = (1; -1; 2)$ và $\vec{n}_Q = (1; -1; 2)$? *Chú ý*: nếu $\overrightarrow{AB}$ và $\vec{n}_Q$ cùng phương thì tích có hướng bằng $\vec{0}$ (có vô số mặt phẳng!). Đổi nhẹ hoặc kiểm tra: ở đây $\overrightarrow{AB} = (1; -1; 2) = \vec{n}_Q$, tức $AB \perp (Q)$, nên mọi mặt phẳng chứa $AB$ đều vuông góc với $(Q)$ — một phát hiện rất hay! Nếu thay $B(2; 1; 1)$ thì $\overrightarrow{AB} = (1; 0; 2)$, khi đó $\vec{n}_P = [\overrightarrow{AB}, \vec{n}_Q] = (2; 0; -1)$, cho mặt phẳng $2(x - 1) - (z + 1) = 0 \iff 2x - z - 3 = 0$.

</details>

6. Cho mặt phẳng $(P)$ đi qua $M(1; 2; 3)$ và cắt các tia $Ox, Oy, Oz$ lần lượt tại $A, B, C$ sao cho $OA = OB = OC > 0$. Viết phương trình mặt phẳng $(P)$.

<details markdown="1">
<summary>Đáp án</summary>

Đặt $OA = OB = OC = a > 0$, khi đó $A(a; 0; 0), B(0; a; 0), C(0; 0; a)$.
Phương trình đoạn chắn: $\dfrac{x}{a} + \dfrac{y}{a} + \dfrac{z}{a} = 1 \iff x + y + z = a$.
Vì $M(1; 2; 3) \in (P)$ nên $1 + 2 + 3 = a \implies a = 6$.
Vậy $(P): x + y + z - 6 = 0$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

7. Công thức khoảng cách giữa hai mặt phẳng song song $(P): Ax + By + Cz + D_1 = 0$ và $(Q): Ax + By + Cz + D_2 = 0$ có thể viết gọn thành $d((P), (Q)) = \dfrac{\lvert D_1 - D_2 \rvert}{\sqrt{A^2 + B^2 + C^2}}$. Một bạn áp dụng ngay công thức này cho $(P): 2x - 2y + z - 3 = 0$ và $(Q'): 4x - 4y + 2z + 12 = 0$ bằng cách tính $\dfrac{\lvert -3 - 12 \rvert}{\sqrt{2^2 + (-2)^2 + 1^2}} = 5$. Bạn ấy sai ở đâu?

<details markdown="1">
<summary>Đáp án</summary>

Bạn ấy quên **đồng bộ hệ số $(A; B; C)$** của hai phương trình trước khi trừ $D_1 - D_2$! Phải chia phương trình $(Q')$ cho $2$ để được $2x - 2y + z + 6 = 0$ (cùng bộ $(2; -2; 1)$ với $(P)$), khi đó khoảng cách đúng là $\dfrac{\lvert -3 - 6 \rvert}{3} = 3$, không phải $5$.

</details>

8. Khi viết phương trình mặt phẳng đi qua $3$ điểm $A(2; 0; 0)$, $B(0; -3; 0)$, $C(0; 0; 4)$, so sánh tốc độ giữa cách dùng **phương trình đoạn chắn** và cách dùng **tích có hướng** $[\overrightarrow{AB}, \overrightarrow{AC}]$. Khi nào không dùng được phương trình đoạn chắn?

<details markdown="1">
<summary>Đáp án</summary>

Phương trình đoạn chắn cho kết quả gần như tức thì ($\dfrac{x}{2} + \dfrac{y}{-3} + \dfrac{z}{4} = 1$), nhanh hơn nhiều so với tính tích có hướng. Tuy nhiên, phương trình đoạn chắn **chỉ dùng được** khi $3$ điểm nằm trên $3$ trục tọa độ và đều khác gốc tọa độ $O$ ($a, b, c \neq 0$); nếu mặt phẳng đi qua $O$ hoặc song song với một trục tọa độ thì phải dùng phương trình tổng quát.

</details>

### Bậc 5: Khám phá mở rộng

9. Trong mặt phẳng $Oxy$, khoảng cách từ $M_0(x_0; y_0)$ đến đường thẳng $Ax + By + C = 0$ là $\dfrac{\lvert Ax_0 + By_0 + C \rvert}{\sqrt{A^2 + B^2}}$. Trong $Oxyz$, khoảng cách từ $M_0(x_0; y_0; z_0)$ đến mặt phẳng $Ax + By + Cz + D = 0$ lại có dạng y hệt chỉ thêm $Cz_0$. Hãy thử chứng minh công thức này bằng **tích vô hướng** của $\vec{n}$ và $\overrightarrow{M_1M_0}$ (với $M_1$ là hình chiếu vuông góc của $M_0$ lên $(P)$)!

10. Nếu mặt phẳng $(P): Ax + By + Cz + D = 0$ chia không gian $Oxyz$ làm hai nửa, làm thế nào chỉ bằng một phép thế số để kiểm tra xem hai điểm $M$ và $N$ nằm **cùng phía** hay **khác phía** đối với mặt phẳng $(P)$?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Chỉ ra một vector pháp tuyến của mặt phẳng $(P): 3x - 4z + 5 = 0$.

<details markdown="1">
<summary>Đáp án</summary>

$\vec{n} = (3; 0; -4)$ (khuyết biến $y$ nên thành phần thứ hai bằng $0$).

</details>

**Bài tập 2 (Thông hiểu).** Viết phương trình mặt phẳng đi qua ba điểm $A(2; 0; 0)$, $B(0; -3; 0)$, $C(0; 0; 4)$.

<details markdown="1">
<summary>Đáp án</summary>

Dùng phương trình đoạn chắn: $\dfrac{x}{2} + \dfrac{y}{-3} + \dfrac{z}{4} = 1 \iff 6x - 4y + 3z - 12 = 0$.

</details>

**Bài tập 3 (Vận dụng).** Viết phương trình mặt phẳng trung trực của đoạn $AB$ với $A(1; 2; -1)$ và $B(3; 0; 5)$.

<details markdown="1">
<summary>Đáp án</summary>

Trung điểm của $AB$ là $I(2; 1; 2)$. VTPT là $\overrightarrow{AB} = (2; -2; 6)$, rút gọn $\vec{n} = (1; -1; 3)$.
Phương trình: $1(x - 2) - 1(y - 1) + 3(z - 2) = 0 \iff x - y + 3z - 7 = 0$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Mặt phẳng $(P): Ax + By + Cz + D = 0$ có VTPT $\vec{n} = (A; B; C) \neq \vec{0}$.
- Nếu $(P)$ chứa hai vector không cùng phương $\vec{u}, \vec{v}$ thì chọn $\vec{n} = [\vec{u}, \vec{v}]$.
- Khoảng cách: $d(M_0, (P)) = \dfrac{\lvert A x_0 + B y_0 + C z_0 + D \rvert}{\sqrt{A^2 + B^2 + C^2}}$.

</div>
