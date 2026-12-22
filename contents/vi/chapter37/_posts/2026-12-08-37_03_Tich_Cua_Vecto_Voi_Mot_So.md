---
layout: post
title: "Tích của một vector với một số"
chapter: '37'
order: 3
lang: vi
categories:
- chapter37
lesson_type: required
excerpt: "Định nghĩa tích k·a, điều kiện ba điểm thẳng hàng qua vector và công thức trung điểm, trọng tâm tam giác."
---

Nhân một vector $\vec{a}$ với số $k = 2$ là kéo dài mũi tên ra gấp đôi theo cùng hướng; nhân với $k = -0{,}5$ là thu ngắn lại một nửa và quay ngược đầu lại. Nhờ phép toán co giãn có hướng này, ta có thể biểu diễn mọi điểm trên một đường thẳng hay cả mặt phẳng bằng ngôn ngữ đại số gọn gàng.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xác định đúng hướng và độ dài của vector $k\vec{a}$ với $k \in \mathbb{R}$;
- vận dụng các tính chất kết hợp, phân phối của phép nhân số với vector để biến đổi biểu thức;
- chứng minh **ba điểm thẳng hàng** hoặc **hai đường thẳng song song** bằng điều kiện cùng phương $\vec{b} = k\vec{a}$;
- sử dụng **hệ thức trung điểm**, **hệ thức trọng tâm** và biểu diễn một vector theo hai vector không cùng phương.

</div>

## Bài toán mở đầu

Trong lập trình đồ họa 2D, để vẽ một tia sáng xuất phát từ ngọn đèn tại $A$ đi qua điểm $B$ và kéo dài gấp rưỡi đoạn $AB$ tới điểm $C$, người lập trình viên không cần dùng thước kẻ hay compa. Họ chỉ viết một dòng lệnh duy nhất: $\overrightarrow{AC} = 1{,}5\,\overrightarrow{AB}$. Tương tự, để đặt một chiếc gương đối xứng qua tâm $A$, họ chỉ cần đổi dấu thành $-1{,}5\,\overrightarrow{AB}$.

Phép nhân một số thực $k$ với một vector đóng vai trò như một "nút phóng to, thu nhỏ và đảo chiều" vạn năng trên mặt phẳng.

**Câu hỏi:** Khi nào hai vector $\vec{a}$ và $\vec{b}$ ($\vec{a} \neq \vec{0}$) nằm trên cùng một đường thẳng hoặc hai đường thẳng song song, và làm sao dùng phép nhân $k\vec{a}$ để kiểm tra xem $3$ điểm $A, B, C$ có thẳng hàng hay không?

## Trực giác và Khám phá

Hãy hình dung phép nhân $k\vec{a}$ giống như việc co giãn một chiếc lò xo có mũi tên:
- **Dấu của $k$ quyết định hướng:** Nếu $k > 0$, mũi tên giữ nguyên hướng cũ; nếu $k < 0$, mũi tên quay ngược $180^\circ$.
- **Giá trị tuyệt đối $\lvert k \rvert$ quyết định độ dài:** Độ dài mới bằng $\lvert k \rvert$ lần độ dài cũ ($\lvert k\vec{a} \rvert = \lvert k \rvert \cdot \lvert \vec{a} \rvert$).
- **Khi $k = 0$ hoặc $\vec{a} = \vec{0}$:** Lò xo co về một điểm duy nhất, ta thu được vector-không $\vec{0}$.

Từ trực giác này, ta hiểu ngay **điều kiện cùng phương**: nếu $\vec{b}$ và $\vec{a}$ ($\vec{a} \neq \vec{0}$) cùng phương, tức là chúng nằm trên hai đường thẳng song song hoặc trùng nhau, thì $\vec{b}$ chẳng qua chỉ là phiên bản "kéo dài/thu ngắn" (và có thể đảo chiều) của $\vec{a}$ với tỉ số $k = \pm\dfrac{\lvert \vec{b} \rvert}{\lvert \vec{a} \rvert}$. Ngược lại, mọi vector có dạng $k\vec{a}$ đều luôn cùng phương với $\vec{a}$.

Đặc biệt, trong mọi tam giác $ABC$, hai vector cạnh $\overrightarrow{AB}$ và $\overrightarrow{AC}$ không cùng phương tạo thành một "cặp trục tọa độ xiên". Bất kì điểm $M$ nào trên mặt phẳng cũng có thể đi tới được bằng cách đi $x$ bước theo hướng $\overrightarrow{AB}$ cộng $y$ bước theo hướng $\overrightarrow{AC}$: $\overrightarrow{AM} = x\overrightarrow{AB} + y\overrightarrow{AC}$. Để chứng minh $3$ điểm $M, N, P$ thẳng hàng, chiến lược chuẩn là biểu diễn cả $\overrightarrow{MN}$ và $\overrightarrow{MP}$ theo cùng cặp $\overrightarrow{AB}, \overrightarrow{AC}$ rồi kiểm tra xem các hệ số của chúng có **tỉ lệ với nhau** hay không!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tích của một số với một vector).**
Cho số thực $k \neq 0$ và vector $\vec{a} \neq \vec{0}$. **Tích của số $k$ với vector $\vec{a}$** là một vector, kí hiệu $k\vec{a}$, được xác định như sau:
- **Hướng:** cùng hướng với $\vec{a}$ nếu $k > 0$, ngược hướng với $\vec{a}$ nếu $k < 0$.
- **Độ dài:** $\lvert k\vec{a} \rvert = \lvert k \rvert \cdot \lvert \vec{a} \rvert$.

Quy ước: $0\vec{a} = \vec{0}$ và $k\vec{0} = \vec{0}$.
</div>

Các tính chất đại số của phép nhân số với vector (với mọi $h, k \in \mathbb{R}$ và mọi vector $\vec{a}, \vec{b}$):
- $k(\vec{a} + \vec{b}) = k\vec{a} + k\vec{b}$; $\quad k(\vec{a} - \vec{b}) = k\vec{a} - k\vec{b}$.
- $(h + k)\vec{a} = h\vec{a} + k\vec{a}$; $\quad h(k\vec{a}) = (hk)\vec{a}$.
- $1\vec{a} = \vec{a}$; $\quad (-1)\vec{a} = -\vec{a}$.

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Điều kiện cùng phương và ba điểm thẳng hàng).**
- Hai vector $\vec{a}$ và $\vec{b}$ ($\vec{a} \neq \vec{0}$) **cùng phương** khi và chỉ khi tồn tại một số thực $k$ sao cho $\vec{b} = k\vec{a}$.
- Ba điểm phân biệt $A, B, C$ **thẳng hàng** khi và chỉ khi tồn tại số thực $k \neq 0$ sao cho $\overrightarrow{AB} = k\overrightarrow{AC}$.
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 2 (Hệ thức trung điểm và trọng tâm).**
- $I$ là **trung điểm** của đoạn thẳng $AB$ khi và chỉ khi với mọi điểm $M$ tùy ý:
  $$\overrightarrow{MA} + \overrightarrow{MB} = 2\overrightarrow{MI}.$$
- $G$ là **trọng tâm** của $\triangle ABC$ khi và chỉ khi với mọi điểm $M$ tùy ý:
  $$\overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC} = 3\overrightarrow{MG}.$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh nhanh.**
- Với trung điểm $I$: $\overrightarrow{MA} + \overrightarrow{MB} = (\overrightarrow{MI} + \overrightarrow{IA}) + (\overrightarrow{MI} + \overrightarrow{IB}) = 2\overrightarrow{MI} + (\overrightarrow{IA} + \overrightarrow{IB}) = 2\overrightarrow{MI} + \vec{0} = 2\overrightarrow{MI}$.
- Tương tự với trọng tâm $G$: $\overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC} = 3\overrightarrow{MG} + (\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC}) = 3\overrightarrow{MG}$. $\blacksquare$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

- **Quên dấu giá trị tuyệt đối ở độ dài:** Khi $k = -3$, độ dài $\lvert -3\vec{a} \rvert = 3\lvert \vec{a} \rvert$ (luôn dương), tuyệt đối không viết $-3\lvert \vec{a} \rvert$.
- **Khẳng định hai đường thẳng song song chỉ từ $\overrightarrow{AB} = k\overrightarrow{CD}$:** Hệ thức $\overrightarrow{AB} = k\overrightarrow{CD}$ ($k \neq 0$) mới chứng tỏ hai giá $AB$ và $CD$ **song song hoặc trùng nhau**. Muốn kết luận $AB \parallel CD$, phải chỉ thêm một điểm không thuộc đường kia (chẳng hạn $A \notin CD$).
- **Nhầm hướng phân chia đoạn thẳng:** Nếu $D$ nằm trên đoạn $BC$ sao cho $BD = 2DC$ thì $\overrightarrow{BD} = \dfrac{2}{3}\overrightarrow{BC}$ (không phải $\dfrac{2}{3}\overrightarrow{CB}$).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Biểu diễn vector trọng tâm).** Cho $\triangle ABC$ có $M$ là trung điểm $BC$ và $G$ là trọng tâm. Biểu diễn $\overrightarrow{AG}$ theo $\overrightarrow{AB}$ và $\overrightarrow{AC}$.

**Lời giải.**
- Vì $M$ là trung điểm $BC$, áp dụng hệ thức trung điểm với điểm $A$ ta có:
  $$\overrightarrow{AB} + \overrightarrow{AC} = 2\overrightarrow{AM} \implies \overrightarrow{AM} = \dfrac{1}{2}(\overrightarrow{AB} + \overrightarrow{AC}).$$
- Vì $G$ là trọng tâm $\triangle ABC$ nên $G$ thuộc đoạn $AM$ với $AG = \dfrac{2}{3}AM$ và cùng hướng:
  $$\overrightarrow{AG} = \dfrac{2}{3}\overrightarrow{AM} = \dfrac{2}{3} \cdot \dfrac{1}{2}(\overrightarrow{AB} + \overrightarrow{AC}) = \dfrac{1}{3}(\overrightarrow{AB} + \overrightarrow{AC}).$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Xác định vị trí điểm từ đẳng thức vector).** Cho đoạn thẳng $AB$. Tìm vị trí điểm $M$ thỏa mãn:

$$2\overrightarrow{MA} + 3\overrightarrow{MB} = \vec{0}.$$

**Lời giải.**
Chèn điểm $A$ vào $\overrightarrow{MB}$ ($\overrightarrow{MB} = \overrightarrow{MA} + \overrightarrow{AB}$):

$$2\overrightarrow{MA} + 3(\overrightarrow{MA} + \overrightarrow{AB}) = \vec{0} \iff 5\overrightarrow{MA} + 3\overrightarrow{AB} = \vec{0} \iff 5\overrightarrow{AM} = 3\overrightarrow{AB} \iff \overrightarrow{AM} = \dfrac{3}{5}\overrightarrow{AB}.$$

Vậy $M$ là điểm nằm trên **đoạn thẳng** $AB$ sao cho $AM = \dfrac{3}{5}AB$ (hay $2MA = 3MB$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Chứng minh ba điểm thẳng hàng).** Cho $\triangle ABC$ có trọng tâm $G$. Lấy điểm $M$ trên cạnh $AB$ sao cho $AM = \dfrac{3}{5}AB$ và điểm $N$ trên cạnh $AC$ sao cho $AN = \dfrac{3}{4}AC$. Chứng minh rằng ba điểm $M, G, N$ thẳng hàng.

**Lời giải.**
Ta biểu diễn hai vector $\overrightarrow{GM}$ và $\overrightarrow{GN}$ theo hai vector không cùng phương $\overrightarrow{AB}, \overrightarrow{AC}$ (nhớ $\overrightarrow{AG} = \dfrac{1}{3}\overrightarrow{AB} + \dfrac{1}{3}\overrightarrow{AC}$):
- $\overrightarrow{GM} = \overrightarrow{AM} - \overrightarrow{AG} = \dfrac{3}{5}\overrightarrow{AB} - \left(\dfrac{1}{3}\overrightarrow{AB} + \dfrac{1}{3}\overrightarrow{AC}\right) = \dfrac{4}{15}\overrightarrow{AB} - \dfrac{1}{3}\overrightarrow{AC} = \dfrac{1}{15}(4\overrightarrow{AB} - 5\overrightarrow{AC})$.
- $\overrightarrow{GN} = \overrightarrow{AN} - \overrightarrow{AG} = \dfrac{3}{4}\overrightarrow{AC} - \left(\dfrac{1}{3}\overrightarrow{AB} + \dfrac{1}{3}\overrightarrow{AC}\right) = -\dfrac{1}{3}\overrightarrow{AB} + \dfrac{5}{12}\overrightarrow{AC} = -\dfrac{1}{12}(4\overrightarrow{AB} - 5\overrightarrow{AC})$.

Suy ra:

$$\overrightarrow{GM} = -\dfrac{12}{15}\overrightarrow{GN} = -\dfrac{4}{5}\overrightarrow{GN}.$$

Hai vector $\overrightarrow{GM}$ và $\overrightarrow{GN}$ cùng phương và chung điểm $G$, vậy ba điểm $M, G, N$ thẳng hàng (hơn nữa $G$ nằm giữa $M$ và $N$).
</div>

## Ứng dụng

1. **Tìm trọng tâm của hệ chất điểm (tâm tỉ cự) trong Cơ học:** Khi đặt hai vật có khối lượng $m_1 = 2\text{ kg}$ tại $A$ và $m_2 = 3\text{ kg}$ tại $B$ trên một thanh nhẹ $AB$, điểm đặt $G$ để thanh cân bằng nằm ngang thỏa mãn $2\overrightarrow{GA} + 3\overrightarrow{GB} = \vec{0}$. Giải giống Ví dụ 2, ta tìm được ngay điểm tựa $G$ cách $A$ một khoảng $\dfrac{3}{5}AB$ (gần vật nặng hơn!).
2. **Phóng to – thu nhỏ hình ảnh trong thiết kế đồ họa (Phép vị tự):** Khi chọn một tâm thu phóng $O$ và hệ số tỉ lệ $k > 0$, mỗi điểm $M$ trên hình vẽ gốc được biến thành điểm $M'$ xác định bởi $\overrightarrow{OM'} = k\overrightarrow{OM}$. Toàn bộ hình ảnh giữ nguyên hình dạng (đồng dạng với tỉ số $k$) chỉ qua một phép nhân vector.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Cho $\triangle ABC$ với $I, J$ lần lượt là trung điểm của $AB$ và $AC$. Biểu diễn vector $\overrightarrow{IJ}$ theo $\overrightarrow{BC}$, và tính $\lvert \overrightarrow{AB} + \overrightarrow{AC} \rvert$ biết trung tuyến $AM = 6\text{ cm}$.

<details markdown="1">
<summary>Đáp án</summary>

- Vì $IJ$ là đường trung bình của $\triangle ABC$ nên $\overrightarrow{IJ} = \dfrac{1}{2}\overrightarrow{BC}$.
- $\overrightarrow{AB} + \overrightarrow{AC} = 2\overrightarrow{AM} \implies \lvert \overrightarrow{AB} + \overrightarrow{AC} \rvert = 2AM = 12\text{ cm}$.

</details>

2. Rút gọn biểu thức vector: $\vec{u} = 2(\vec{a} - 3\vec{b}) + 3(2\vec{b} + \vec{a}) - 5\vec{a}$.

<details markdown="1">
<summary>Đáp án</summary>

$$\vec{u} = (2\vec{a} - 6\vec{b}) + (6\vec{b} + 3\vec{a}) - 5\vec{a} = (2 + 3 - 5)\vec{a} + (-6 + 6)\vec{b} = \vec{0}.$$

</details>

### Bậc 2: Hiểu khái niệm

3. Cho đoạn thẳng $AB$ có độ dài $10\text{ cm}$. Xác định vị trí điểm $M$ sao cho $\overrightarrow{MA} = -4\overrightarrow{MB}$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $\overrightarrow{MA} = -4\overrightarrow{MB}$ ($k = -4 < 0$) nên $M, A, B$ thẳng hàng, hai vector $\overrightarrow{MA}$ và $\overrightarrow{MB}$ ngược hướng (tức $M$ nằm **giữa** $A$ và $B$), và $MA = 4MB$.
Vì $MA + MB = AB = 10\text{ cm}$ nên $4MB + MB = 10 \implies MB = 2\text{ cm}$ và $MA = 8\text{ cm}$.

</details>

4. Cho hai vector $\vec{a}, \vec{b}$ không cùng phương. Tìm các số thực $x, y$ biết:
   $$(2x - 1)\vec{a} + (y + 3)\vec{b} = 3\vec{a} - 2\vec{b}.$$

<details markdown="1">
<summary>Đáp án</summary>

Chuyển vế: $(2x - 4)\vec{a} + (y + 5)\vec{b} = \vec{0}$.
Vì $\vec{a}, \vec{b}$ không cùng phương nên hệ số của chúng phải đồng thời bằng $0$:
$2x - 4 = 0 \implies x = 2$; $\quad y + 5 = 0 \implies y = -5$.

</details>

![Minh họa Bậc 1 & Bậc 2: Đường trung bình, trung tuyến và điểm M chia đoạn AB theo tỉ số -4]({{ site.baseurl }}/public/images/chapter37/ex_37_03_b1_b2_scalar_div.svg)

### Bậc 3: Phân tích và Chứng minh

5. Cho $\triangle ABC$, gọi $G$ là trọng tâm và $O$ là một điểm bất kì trên mặt phẳng. Chứng minh rằng:
   $$\overrightarrow{OG} = \dfrac{1}{3}(\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC}).$$

<details markdown="1">
<summary>Đáp án</summary>

Áp dụng hệ thức trọng tâm $\overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC} = 3\overrightarrow{MG}$ với điểm $M$ chính là $O$:
$\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} = 3\overrightarrow{OG} \implies \overrightarrow{OG} = \dfrac{1}{3}(\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC})$.

</details>

6. Cho tứ giác $ABCD$. Gọi $M, N$ lần lượt là trung điểm của $AB$ và $CD$, và $I$ là trung điểm của $MN$. Chứng minh rằng với mọi điểm $O$ bất kì:
   $$\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD} = 4\overrightarrow{OI}.$$

<details markdown="1">
<summary>Đáp án</summary>

- Vì $M$ là trung điểm $AB$: $\overrightarrow{OA} + \overrightarrow{OB} = 2\overrightarrow{OM}$.
- Vì $N$ là trung điểm $CD$: $\overrightarrow{OC} + \overrightarrow{OD} = 2\overrightarrow{ON}$.
- Cộng vế theo vế và dùng $I$ là trung điểm $MN$:
  $\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD} = 2(\overrightarrow{OM} + \overrightarrow{ON}) = 2(2\overrightarrow{OI}) = 4\overrightarrow{OI}$.

</details>

![Minh họa Bậc 3: Hệ thức trọng tâm OG và trung điểm đoạn nối trung điểm tứ giác 4OI]({{ site.baseurl }}/public/images/chapter37/ex_37_03_b3_quad_midpoint.svg)

### Bậc 4: So sánh và Tư duy phản biện

7. Trong Bài 4 ở trên, tại sao điều kiện *"$\vec{a}, \vec{b}$ không cùng phương"* lại bắt buộc để suy ra $x\vec{a} + y\vec{b} = \vec{0} \implies x = y = 0$? Cho một phản ví dụ khi $\vec{a}, \vec{b}$ cùng phương!

<details markdown="1">
<summary>Đáp án</summary>

Nếu $\vec{a}, \vec{b}$ **cùng phương**, chẳng hạn $\vec{b} = 2\vec{a}$ (với $\vec{a} \neq \vec{0}$), thì khi chọn $x = 2, y = -1$ (khác $0$), ta vẫn có $2\vec{a} + (-1)(2\vec{a}) = \vec{0}$!
Chỉ khi $\vec{a}, \vec{b}$ **không cùng phương** (độc lập tuyến tính), biểu diễn một vector theo $\vec{a}, \vec{b}$ mới là **duy nhất**.

</details>

8. Một bạn học sinh chứng minh $AB \parallel CD$ bằng cách viết: *"Ta có $\overrightarrow{AB} = 2\overrightarrow{CD}$, suy ra $AB \parallel CD$."* Lập luận này còn thiếu bước kiểm tra nào để hoàn chỉnh $100\%$?

<details markdown="1">
<summary>Đáp án</summary>

Từ $\overrightarrow{AB} = 2\overrightarrow{CD}$ mới suy ra hai vector cùng phương, tức là hai đường thẳng $AB$ và $CD$ **song song hoặc trùng nhau**. Để kết luận $AB \parallel CD$, cần chỉ ra thêm rằng bốn điểm $A, B, C, D$ không cùng nằm trên một đường thẳng (ví dụ dựa vào giả thiết hình bình hành, tam giác, hay một điểm như $A$ không nằm trên đường thẳng $CD$).

</details>

### Bậc 5: Khám phá mở rộng

9. Trong Ví dụ 3, điểm $M$ chia cạnh $AB$ theo tỉ lệ $\dfrac{AM}{AB} = \dfrac{3}{5}$ và điểm $N$ chia cạnh $AC$ theo tỉ lệ $\dfrac{AN}{AC} = \dfrac{3}{4}$, thì đường thẳng $MN$ lại đi qua đúng trọng tâm $G$. Hãy thử đặt $\overrightarrow{AM} = x\overrightarrow{AB}$ và $\overrightarrow{AN} = y\overrightarrow{AC}$ ($x, y \neq 0$) rồi tìm xem $x$ và $y$ cần thỏa mãn phương trình đẹp nào để $M, G, N$ thẳng hàng! (Kiểm tra lại với $x = \dfrac{3}{5}, y = \dfrac{3}{4}$.)

10. Nếu cho trước một đoạn thẳng $AB$, tập hợp tất cả các điểm $M$ có dạng $\overrightarrow{OM} = t\overrightarrow{OA} + (1 - t)\overrightarrow{OB}$ (với $t \in \mathbb{R}$) tạo thành hình gì trên mặt phẳng? Còn nếu giới hạn thêm $0 \le t \le 1$ thì tạo thành hình gì?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho $I$ là trung điểm đoạn $AB$, khẳng định nào đúng: $\overrightarrow{AB} = 2\overrightarrow{AI}$ hay $\overrightarrow{AB} = -2\overrightarrow{IA}$?

<details markdown="1">
<summary>Đáp án</summary>

$\overrightarrow{AB} = 2\overrightarrow{AI}$ đúng (cùng hướng và dài gấp đôi). Còn $\overrightarrow{AB} = -2\overrightarrow{IA} = 2\overrightarrow{AI}$ cũng đúng!

</details>

![Minh họa Luyện tập thêm: Điểm D chia cạnh BC và chứng minh ba điểm B, I, K thẳng hàng]({{ site.baseurl }}/public/images/chapter37/ex_37_03_lt_collinear.svg)

**Bài tập 2 (Thông hiểu).** Cho $\triangle ABC$, gọi $D$ là điểm thoả mãn $\overrightarrow{BD} = \dfrac{1}{3}\overrightarrow{BC}$. Biểu diễn $\overrightarrow{AD}$ theo $\overrightarrow{AB}$ và $\overrightarrow{AC}$.

<details markdown="1">
<summary>Đáp án</summary>

$\overrightarrow{AD} = \overrightarrow{AB} + \overrightarrow{BD} = \overrightarrow{AB} + \dfrac{1}{3}\overrightarrow{BC} = \overrightarrow{AB} + \dfrac{1}{3}(\overrightarrow{AC} - \overrightarrow{AB}) = \dfrac{2}{3}\overrightarrow{AB} + \dfrac{1}{3}\overrightarrow{AC}$.

</details>

**Bài tập 3 (Vận dụng).** Cho $\triangle ABC$ có trọng tâm $G$, gọi $I$ là trung điểm $AG$ và $K$ thuộc $AC$ sao cho $AK = \dfrac{1}{5}AC$. Chứng minh $B, I, K$ thẳng hàng.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $\overrightarrow{BI} = \overrightarrow{BA} + \overrightarrow{AI} = -\overrightarrow{AB} + \dfrac{1}{2}\overrightarrow{AG} = -\overrightarrow{AB} + \dfrac{1}{6}(\overrightarrow{AB} + \overrightarrow{AC}) = -\dfrac{5}{6}\overrightarrow{AB} + \dfrac{1}{6}\overrightarrow{AC} = \dfrac{1}{6}(-5\overrightarrow{AB} + \overrightarrow{AC})$.
Lại có $\overrightarrow{BK} = \overrightarrow{BA} + \overrightarrow{AK} = -\overrightarrow{AB} + \dfrac{1}{5}\overrightarrow{AC} = \dfrac{1}{5}(-5\overrightarrow{AB} + \overrightarrow{AC})$.
Suy ra $\overrightarrow{BI} = \dfrac{5}{6}\overrightarrow{BK}$, nên $B, I, K$ thẳng hàng!

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Tích $k\vec{a}$ có độ dài $\lvert k \rvert \cdot \lvert \vec{a} \rvert$; cùng hướng với $\vec{a}$ nếu $k > 0$, ngược hướng nếu $k < 0$.
- **Điều kiện thẳng hàng:** $A, B, C$ thẳng hàng $\iff \overrightarrow{AB} = k\overrightarrow{AC}$ ($k \neq 0$).
- **Trung điểm $I$ của $AB$:** $\overrightarrow{MA} + \overrightarrow{MB} = 2\overrightarrow{MI}$.
- **Trọng tâm $G$ của $\triangle ABC$:** $\overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC} = 3\overrightarrow{MG}$.

</div>
