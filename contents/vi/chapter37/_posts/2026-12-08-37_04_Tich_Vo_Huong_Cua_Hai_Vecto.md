---
layout: post
title: "Tích vô hướng của hai vector"
chapter: '37'
order: 4
lang: vi
categories:
- chapter37
lesson_type: required
excerpt: "Góc giữa hai vector, định nghĩa tích vô hướng u.v, điều kiện vuông góc và ứng dụng tính công cơ học trong Vật lí."
---

Khi kéo một chiếc va-li bằng lực $\vec{F}$ hợp với mặt sàn một góc $\alpha$ đi quãng đường $\vec{d}$, công cơ học sinh ra là $A = \lvert \vec{F} \rvert \cdot \lvert \vec{d} \rvert \cdot \cos\alpha$. Toán học gọi phép nhân tạo ra một **con số thực** (thay vì một vector mới) như vậy là **tích vô hướng** — thước đo chuẩn xác nhất cho góc và điều kiện vuông góc trong hình học lẫn Vật lí.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xác định đúng **góc giữa hai vector** $(\vec{a}, \vec{b})$ bằng cách đưa về **chung điểm đầu**;
- tính **tích vô hướng** $\vec{a} \cdot \vec{b} = \lvert \vec{a} \rvert \cdot \lvert \vec{b} \rvert \cdot \cos(\vec{a}, \vec{b})$ và vận dụng tính chất giao hoán, phân phối;
- chứng minh hai vector hoặc hai đường thẳng **vuông góc** nhờ điều kiện $\vec{a} \cdot \vec{b} = 0$;
- ứng dụng **bình phương vô hướng** $\vec{a}^2 = \lvert \vec{a} \rvert^2$ để tính độ dài đoạn thẳng và tính **công cơ học** trong Vật lí.

</div>

## Bài toán mở đầu

Hãy tưởng tượng bạn kéo một chiếc xe trượt tuyết đi ngang trên mặt đất bằng một sợi dây. Nếu bạn kéo sợi dây **song song với mặt đất**, toàn bộ lực kéo đều giúp xe tiến về phía trước. Nếu bạn kéo **xiên lên một góc $60^\circ$**, chỉ một phần lực kéo có tác dụng đẩy xe đi ngang, phần còn lại chỉ nhấc nhẹ xe lên. Còn nếu bạn kéo **thẳng đứng vuông góc lên trời ($90^\circ$)**, lực kéo đó hoàn toàn **không sinh công** theo phương ngang!

Đại lượng $\cos\alpha$ xuất hiện một cách tự nhiên để đo "mức độ đồng hành" giữa hai hướng. Khi nhân độ lớn hai vector với $\cos\alpha$, ta thu được một con số duy nhất gói gọn cả độ dài lẫn góc lệch giữa chúng.

**Câu hỏi:** Khi hai vector nằm ở hai vị trí rời nhau (như $\overrightarrow{AB}$ và $\overrightarrow{BC}$ trong một tam giác), ta xác định góc giữa chúng như thế nào để không bị nhầm góc trong với góc ngoài, và dấu của tích vô hướng tiết lộ điều gì về góc đó?

## Trực giác và Khám phá

Để đo góc giữa hai mũi tên $\vec{a}$ và $\vec{b}$, quy tắc vàng là: **luôn tịnh tiến chúng về chung một điểm đầu** (giống như đặt hai chiếc kim đồng hồ chung một trục quay). Khi đã chung gốc $O$ ($\vec{a} = \overrightarrow{OA}, \vec{b} = \overrightarrow{OB}$), góc $(\vec{a}, \vec{b})$ chính là $\widehat{AOB}$ nằm trong đoạn $[0^\circ; 180^\circ]$:
- Nếu $\vec{a}, \vec{b}$ **cùng hướng**: góc bằng $0^\circ$ ($\cos 0^\circ = 1$), tích vô hướng đạt cực đại $+\lvert \vec{a} \rvert \lvert \vec{b} \rvert$.
- Nếu góc **nhọn** ($0^\circ < \alpha < 90^\circ$): $\cos\alpha > 0 \implies \vec{a} \cdot \vec{b} > 0$ (hai vector "hướng về cùng một phía").
- Nếu **vuông góc** ($\alpha = 90^\circ$): $\cos 90^\circ = 0 \implies \vec{a} \cdot \vec{b} = 0$.
- Nếu góc **tù** ($90^\circ < \alpha < 180^\circ$) hoặc **ngược hướng** ($\alpha = 180^\circ$): $\cos\alpha < 0 \implies \vec{a} \cdot \vec{b} < 0$ (hai vector "kéo ngược nhau").

Một chi tiết rất hữu ích nữa là **bình phương vô hướng**: khi nhân một vector với chính nó, góc bằng $0^\circ$ nên $\vec{a} \cdot \vec{a} = \lvert \vec{a} \rvert^2$. Nhờ tính chất phân phối, ta có thể tính độ dài của bất kì tổ hợp vector nào bằng cách bình phương lên và khai triển hệt như hằng đẳng thức $(x + y)^2 = x^2 + 2xy + y^2$!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Góc giữa hai vector và tích vô hướng).**
- Cho hai vector $\vec{a}, \vec{b}$ khác $\vec{0}$. Từ một điểm $O$ bất kì, dựng $\overrightarrow{OA} = \vec{a}$ và $\overrightarrow{OB} = \vec{b}$. Khi đó số đo góc $\widehat{AOB}$ (từ $0^\circ$ đến $180^\circ$) gọi là **góc giữa hai vector** $\vec{a}$ và $\vec{b}$, kí hiệu $(\vec{a}, \vec{b})$.
- **Tích vô hướng** của hai vector $\vec{a}$ và $\vec{b}$ (khác $\vec{0}$) là một **số thực**, kí hiệu $\vec{a} \cdot \vec{b}$, được xác định bởi công thức:
  $$\vec{a} \cdot \vec{b} = \lvert \vec{a} \rvert \cdot \lvert \vec{b} \rvert \cdot \cos(\vec{a}, \vec{b}).$$

Quy ước: nếu $\vec{a} = \vec{0}$ hoặc $\vec{b} = \vec{0}$ thì $\vec{a} \cdot \vec{b} = 0$.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter37/37_04_tich_vo_huong.svg' | relative_url }}" alt="Tích vô hướng và góc giữa hai vector" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Điều kiện vuông góc và các quy tắc đại số).**
Với mọi vector $\vec{a}, \vec{b}, \vec{c}$ và mọi số thực $k$:

1. **Điều kiện vuông góc:** $\vec{a} \perp \vec{b} \iff \vec{a} \cdot \vec{b} = 0$ (với $\vec{a}, \vec{b} \neq \vec{0}$).
2. **Bình phương vô hướng:** $\vec{a}^2 = \vec{a} \cdot \vec{a} = \lvert \vec{a} \rvert^2$.
3. **Tính chất đại số:**
   - Giao hoán: $\vec{a} \cdot \vec{b} = \vec{b} \cdot \vec{a}$.
   - Phân phối: $\vec{a} \cdot (\vec{b} + \vec{c}) = \vec{a} \cdot \vec{b} + \vec{a} \cdot \vec{c}$.
   - Kết hợp với nhân số: $(k\vec{a}) \cdot \vec{b} = k(\vec{a} \cdot \vec{b}) = \vec{a} \cdot (k\vec{b})$.
</div>

Từ tính chất phân phối và bình phương vô hướng, ta thu được các hằng đẳng thức vector:
$$(\vec{a} + \vec{b})^2 = \vec{a}^2 + 2\vec{a}\cdot\vec{b} + \vec{b}^2, \qquad (\vec{a} - \vec{b})^2 = \vec{a}^2 - 2\vec{a}\cdot\vec{b} + \vec{b}^2.$$

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

- **Không đưa về chung gốc khi đọc góc:** Trong $\triangle ABC$ đều, góc giữa $\overrightarrow{AB}$ và $\overrightarrow{BC}$ **không phải $60^\circ$**, vì điểm cuối của $\overrightarrow{AB}$ chạm điểm đầu của $\overrightarrow{BC}$ (nối đuôi, chưa chung gốc!). Phải đổi $\overrightarrow{AB} = -\overrightarrow{BA}$ hoặc tịnh tiến $\overrightarrow{AB}$ tới $B$ để thấy góc thực sự là góc ngoài $180^\circ - 60^\circ = 120^\circ$.
- **Quên rằng tích vô hướng là một số thực:** Kết quả của $\vec{a} \cdot \vec{b}$ là một con số (có thể dương, âm hoặc bằng $0$), không phải một vector. Không bao giờ viết $(\vec{a} \cdot \vec{b}) \cdot \vec{c}$ như phép nhân kết hợp ba vector vì $\vec{a} \cdot \vec{b}$ đã là một số thực!
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính tích vô hướng trong tam giác đều).** Cho $\triangle ABC$ đều cạnh $a$. Tính $\overrightarrow{AB} \cdot \overrightarrow{AC}$ và $\overrightarrow{AB} \cdot \overrightarrow{BC}$.

**Lời giải.**
- Hai vector $\overrightarrow{AB}$ và $\overrightarrow{AC}$ đã chung gốc $A$, góc giữa chúng là $\widehat{BAC} = 60^\circ$:
  $$\overrightarrow{AB} \cdot \overrightarrow{AC} = AB \cdot AC \cdot \cos 60^\circ = a \cdot a \cdot \dfrac{1}{2} = \dfrac{a^2}{2}.$$
- Với $\overrightarrow{AB}$ và $\overrightarrow{BC}$: viết $\overrightarrow{AB} = -\overrightarrow{BA}$ để đưa về chung gốc $B$ với $\overrightarrow{BC}$ (góc $\widehat{ABC} = 60^\circ$):
  $$\overrightarrow{AB} \cdot \overrightarrow{BC} = (-\overrightarrow{BA}) \cdot \overrightarrow{BC} = - (BA \cdot BC \cdot \cos 60^\circ) = -\dfrac{a^2}{2}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Khai triển tích vô hướng và tính độ dài bằng bình phương vô hướng).**
a) Cho $\lvert \vec{a} \rvert = 3$, $\lvert \vec{b} \rvert = 4$ và $(\vec{a}, \vec{b}) = 60^\circ$. Tính $(\vec{a} + 2\vec{b}) \cdot (\vec{a} - \vec{b})$.
b) Cho $\triangle ABC$ có $AB = 5$, $AC = 8$ và $\widehat{A} = 60^\circ$. Dùng tích vô hướng để tính độ dài cạnh $BC$.

**Lời giải.**
a) Trước hết $\vec{a} \cdot \vec{b} = 3 \cdot 4 \cdot \cos 60^\circ = 6$. Khai triển theo tính chất phân phối:
$$(\vec{a} + 2\vec{b}) \cdot (\vec{a} - \vec{b}) = \vec{a}^2 - \vec{a}\cdot\vec{b} + 2\vec{b}\cdot\vec{a} - 2\vec{b}^2 = \lvert \vec{a} \rvert^2 + \vec{a}\cdot\vec{b} - 2\lvert \vec{b} \rvert^2 = 3^2 + 6 - 2 \cdot 4^2 = 9 + 6 - 32 = -17.$$

b) Ta có $\overrightarrow{AB} \cdot \overrightarrow{AC} = 5 \cdot 8 \cdot \cos 60^\circ = 20$. Biểu diễn $\overrightarrow{BC} = \overrightarrow{AC} - \overrightarrow{AB}$ rồi bình phương vô hướng:
$$BC^2 = \overrightarrow{BC}^2 = (\overrightarrow{AC} - \overrightarrow{AB})^2 = AC^2 - 2\overrightarrow{AB}\cdot\overrightarrow{AC} + AB^2 = 8^2 - 2 \cdot 20 + 5^2 = 64 - 40 + 25 = 49.$$
Vậy $BC = \sqrt{49} = 7$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tìm điều kiện để hai vector vuông góc).** Cho $\lvert \vec{a} \rvert = 2$, $\lvert \vec{b} \rvert = 3$ và $(\vec{a}, \vec{b}) = 60^\circ$. Tìm số thực $k$ sao cho vector $\vec{u} = \vec{a} + k\vec{b}$ vuông góc với vector $\vec{v} = \vec{a} - \vec{b}$.

**Lời giải.**
Ta có $\vec{a} \cdot \vec{b} = 2 \cdot 3 \cdot \cos 60^\circ = 3$.
Để $\vec{u} \perp \vec{v}$ thì $\vec{u} \cdot \vec{v} = 0$:

$$(\vec{a} + k\vec{b}) \cdot (\vec{a} - \vec{b}) = 0 \iff \vec{a}^2 + (k - 1)\vec{a}\cdot\vec{b} - k\vec{b}^2 = 0.$$

Thay $\vec{a}^2 = 4$, $\vec{b}^2 = 9$, $\vec{a}\cdot\vec{b} = 3$:

$$4 + 3(k - 1) - 9k = 0 \iff 1 - 6k = 0 \iff k = \dfrac{1}{6}.$$

Vậy $k = \dfrac{1}{6}$.
</div>

## Ứng dụng

1. **Công cơ học trong Vật lí:** Một lực $\vec{F}$ không đổi tác dụng lên vật làm vật dịch chuyển theo vector $\vec{d}$ thì công cơ học sinh ra đúng bằng tích vô hướng $A = \vec{F} \cdot \vec{d} = \lvert \vec{F} \rvert \cdot \lvert \vec{d} \rvert \cdot \cos\alpha$:
   - Nếu $\alpha < 90^\circ$: $A > 0$ (công phát động, lực giúp vật chuyển động).
   - Nếu $\alpha = 90^\circ$: $A = 0$ (ví dụ trọng lực vuông góc với mặt sàn nằm ngang nên không sinh công khi vật trượt ngang).
   - Nếu $\alpha > 90^\circ$: $A < 0$ (công cản, ví dụ lực ma sát ngược hướng chuyển động với $\alpha = 180^\circ$).
2. **Định lí Cosin trong tam giác:** Như đã thấy ở Ví dụ 2b, phép bình phương $\overrightarrow{BC}^2 = (\overrightarrow{AC} - \overrightarrow{AB})^2$ tự động cho ta định lí Cosin nổi tiếng: $BC^2 = AB^2 + AC^2 - 2 \cdot AB \cdot AC \cdot \cos A$.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Cho $\lvert \vec{a} \rvert = 6$, $\lvert \vec{b} \rvert = 5$ và $(\vec{a}, \vec{b}) = 60^\circ$. Tính $\vec{a} \cdot \vec{b}$ và $\lvert \vec{a} + \vec{b} \rvert$.

<details markdown="1">
<summary>Đáp án</summary>

- $\vec{a} \cdot \vec{b} = 6 \cdot 5 \cdot \cos 60^\circ = 30 \cdot \dfrac{1}{2} = 15$.
- $\lvert \vec{a} + \vec{b} \rvert^2 = \vec{a}^2 + 2\vec{a}\cdot\vec{b} + \vec{b}^2 = 36 + 2 \cdot 15 + 25 = 91 \implies \lvert \vec{a} + \vec{b} \rvert = \sqrt{91}$.

</details>

2. Cho $\triangle ABC$ vuông tại $A$ có $AB = 3\text{ cm}, AC = 4\text{ cm}$. Tính $\overrightarrow{BA} \cdot \overrightarrow{BC}$.

<details markdown="1">
<summary>Đáp án</summary>

$BC = \sqrt{3^2 + 4^2} = 5\text{ cm}$. Hai vector $\overrightarrow{BA}$ và $\overrightarrow{BC}$ chung gốc $B$, có $\cos B = \dfrac{AB}{BC} = \dfrac{3}{5}$.
Do đó $\overrightarrow{BA} \cdot \overrightarrow{BC} = BA \cdot BC \cdot \cos B = 3 \cdot 5 \cdot \dfrac{3}{5} = 9$.

</details>

### Bậc 2: Hiểu khái niệm

3. Khi nào tích vô hướng $\vec{a} \cdot \vec{b}$ bằng $\lvert \vec{a} \rvert \cdot \lvert \vec{b} \rvert$? Khi nào bằng $-\lvert \vec{a} \rvert \cdot \lvert \vec{b} \rvert$?

<details markdown="1">
<summary>Đáp án</summary>

- $\vec{a} \cdot \vec{b} = \lvert \vec{a} \rvert \cdot \lvert \vec{b} \rvert \iff \cos(\vec{a}, \vec{b}) = 1 \iff (\vec{a}, \vec{b}) = 0^\circ$ (hai vector **cùng hướng**).
- $\vec{a} \cdot \vec{b} = -\lvert \vec{a} \rvert \cdot \lvert \vec{b} \rvert \iff \cos(\vec{a}, \vec{b}) = -1 \iff (\vec{a}, \vec{b}) = 180^\circ$ (hai vector **ngược hướng**).
(Cũng đúng hiển nhiên nếu một trong hai vector là $\vec{0}$.)

</details>

4. Một người xách một chiếc cặp nặng $20\text{ N}$ đi đều trên hành lang nằm ngang dài $15\text{ m}$. Công do lực nâng của tay người đó sinh ra bằng bao nhiêu? Giải thích bằng tích vô hướng.

<details markdown="1">
<summary>Đáp án</summary>

Lực nâng $\vec{F}$ hướng thẳng đứng lên trên, còn vector dịch chuyển $\vec{d}$ hướng nằm ngang dọc hành lang, nên $(\vec{F}, \vec{d}) = 90^\circ$.
Do đó công cơ học $A = \vec{F} \cdot \vec{d} = 20 \cdot 15 \cdot \cos 90^\circ = 0\text{ J}$.

</details>

![Minh họa Bậc 1 & Bậc 2: Tích vô hướng trong tam giác vuông 3-4-5 và công bằng 0 khi F vuông góc d]({{ site.baseurl }}/public/images/chapter37/ex_37_04_b1_b2_dot_work.svg)

### Bậc 3: Phân tích và Chứng minh

5. Cho hình vuông $ABCD$ cạnh $a$. Gọi $M$ là trung điểm $BC$ và $N$ là trung điểm $CD$. Dùng tích vô hướng để chứng minh rằng $AM \perp BN$.

<details markdown="1">
<summary>Đáp án</summary>

Biểu diễn theo hai vector vuông góc $\overrightarrow{AB}, \overrightarrow{AD}$ (chú ý $\overrightarrow{AB} \cdot \overrightarrow{AD} = 0$ và $AB^2 = AD^2 = a^2$):
- $\overrightarrow{AM} = \overrightarrow{AB} + \overrightarrow{BM} = \overrightarrow{AB} + \dfrac{1}{2}\overrightarrow{AD}$.
- $\overrightarrow{BN} = \overrightarrow{BC} + \overrightarrow{CN} = \overrightarrow{AD} - \dfrac{1}{2}\overrightarrow{AB}$.
Tính tích vô hướng:
$$\overrightarrow{AM} \cdot \overrightarrow{BN} = \left(\overrightarrow{AB} + \dfrac{1}{2}\overrightarrow{AD}\right)\cdot\left(-\dfrac{1}{2}\overrightarrow{AB} + \overrightarrow{AD}\right) = -\dfrac{1}{2}AB^2 + \dfrac{1}{2}AD^2 + \left(1 - \dfrac{1}{4}\right)\overrightarrow{AB}\cdot\overrightarrow{AD} = -\dfrac{1}{2}a^2 + \dfrac{1}{2}a^2 + 0 = 0.$$
Vậy $\overrightarrow{AM} \perp \overrightarrow{BN}$, suy ra $AM \perp BN$.

</details>

6. Chứng minh rằng với $4$ điểm $A, B, C, D$ bất kì trên mặt phẳng, ta luôn có đẳng thức:
   $$\overrightarrow{AB} \cdot \overrightarrow{CD} + \overrightarrow{AC} \cdot \overrightarrow{DB} + \overrightarrow{AD} \cdot \overrightarrow{BC} = 0$$
   (và từ đó suy ra ba đường cao trong một tam giác đồng quy tại trực tâm!).

<details markdown="1">
<summary>Đáp án</summary>

Chọn $A$ làm gốc và đổi tất cả về các vector gốc $A$: $\overrightarrow{CD} = \overrightarrow{AD} - \overrightarrow{AC}$, $\;\overrightarrow{DB} = \overrightarrow{AB} - \overrightarrow{AD}$, $\;\overrightarrow{BC} = \overrightarrow{AC} - \overrightarrow{AB}$.
Thay vào vế trái:
$$\overrightarrow{AB}\cdot(\overrightarrow{AD} - \overrightarrow{AC}) + \overrightarrow{AC}\cdot(\overrightarrow{AB} - \overrightarrow{AD}) + \overrightarrow{AD}\cdot(\overrightarrow{AC} - \overrightarrow{AB})$$
$$= (\overrightarrow{AB}\cdot\overrightarrow{AD} - \overrightarrow{AD}\cdot\overrightarrow{AB}) + (\overrightarrow{AC}\cdot\overrightarrow{AB} - \overrightarrow{AB}\cdot\overrightarrow{AC}) + (\overrightarrow{AD}\cdot\overrightarrow{AC} - \overrightarrow{AC}\cdot\overrightarrow{AD}) = 0.$$
*Hệ quả:* Nếu $D$ là giao điểm hai đường cao từ $B$ và $C$ của $\triangle ABC$ ($\overrightarrow{AC}\cdot\overrightarrow{DB} = 0$ và $\overrightarrow{AB}\cdot\overrightarrow{CD} = 0$), thì số hạng còn lại $\overrightarrow{AD}\cdot\overrightarrow{BC} = 0$, tức $AD \perp BC$!

</details>

![Minh họa Bậc 3: Chứng minh AM vuông góc BN trong hình vuông và trực tâm tam giác]({{ site.baseurl }}/public/images/chapter37/ex_37_04_b3_square_ortho.svg)

### Bậc 4: So sánh và Tư duy phản biện

7. Trong phép nhân số thực thông thường, từ $a \cdot b = a \cdot c$ (với $a \neq 0$) ta luôn suy ra $b = c$. Với tích vô hướng của vector, nếu $\vec{a} \cdot \vec{b} = \vec{a} \cdot \vec{c}$ (với $\vec{a} \neq \vec{0}$), ta có suy ra được $\vec{b} = \vec{c}$ không? Hãy lấy một ví dụ hình học minh họa!

<details markdown="1">
<summary>Đáp án</summary>

**Không thể suy ra $\vec{b} = \vec{c}$!** Từ $\vec{a} \cdot \vec{b} = \vec{a} \cdot \vec{c}$ ta chỉ suy ra $\vec{a} \cdot (\vec{b} - \vec{c}) = 0$, nghĩa là hoặc $\vec{b} = \vec{c}$, hoặc $\vec{b} - \vec{c}$ **vuông góc** với $\vec{a}$.
*Ví dụ:* Lấy $\vec{a} = \overrightarrow{AB} \neq \vec{0}$, $\vec{b} = \overrightarrow{AB}$ và $\vec{c} = \overrightarrow{AB} + \overrightarrow{BD}$ với $BD \perp AB$. Khi đó $\vec{b} \neq \vec{c}$ nhưng $\vec{a} \cdot \vec{c} = \vec{a} \cdot \vec{b} + \vec{a}\cdot\overrightarrow{BD} = \vec{a} \cdot \vec{b}$.

</details>

8. Tính biểu thức $\overrightarrow{BA} \cdot \overrightarrow{BC}$ trong Bài 2 bằng hai cách:
   - Cách 1: Dùng định nghĩa $\lvert \overrightarrow{BA} \rvert \cdot \lvert \overrightarrow{BC} \rvert \cdot \cos B$.
   - Cách 2: Tách $\overrightarrow{BC} = \overrightarrow{BA} + \overrightarrow{AC}$ rồi dùng tính chất phân phối và $\overrightarrow{BA} \perp \overrightarrow{AC}$.
   Cách nào nhanh hơn khi đề bài không cho trước góc $B$?

<details markdown="1">
<summary>Đáp án</summary>

**Cách 2** nhanh và gọn hơn hẳn: $\overrightarrow{BA} \cdot \overrightarrow{BC} = \overrightarrow{BA} \cdot (\overrightarrow{BA} + \overrightarrow{AC}) = BA^2 + 0 = 3^2 = 9$ (thậm chí không cần tính cạnh huyền $BC = 5$ hay $\cos B$!). Ý nghĩa hình học: tích vô hướng bằng độ dài $BA$ nhân với **hình chiếu vuông góc** của $\overrightarrow{BC}$ lên phương $BA$ (chính là $BA$).

</details>

![Minh họa Bậc 4 & Luyện tập thêm: Phản ví dụ cùng hình chiếu vuông góc và công kéo vật góc 30°]({{ site.baseurl }}/public/images/chapter37/ex_37_04_b4_lt_proj_work.svg)

### Bậc 5: Khám phá mở rộng

9. Quan sát lại Cách 2 ở Bài 8: tích vô hướng $\overrightarrow{BA} \cdot \overrightarrow{BC}$ đúng bằng $BA^2$ bất kể điểm $C$ nằm ở đâu trên đường thẳng vuông góc với $AB$ tại $A$. Điều này gợi mở ý nghĩa hình học gì của tích vô hướng $\vec{a} \cdot \vec{b}$ thông qua **hình chiếu vuông góc** của $\vec{b}$ lên giá của $\vec{a}$?

10. Trong chương sau khi học về **tọa độ của vector** trên mặt phẳng $Oxy$: giả sử $\vec{a} = (x_1; y_1)$ và $\vec{b} = (x_2; y_2)$, tức là $\vec{a} = x_1\vec{i} + y_1\vec{j}$ và $\vec{b} = x_2\vec{i} + y_2\vec{j}$ (với hai vector đơn vị vuông góc $\vec{i}^2 = \vec{j}^2 = 1$ và $\vec{i}\cdot\vec{j} = 0$). Hãy thử nhân phân phối $\vec{a} \cdot \vec{b}$ để tự khám phá công thức tính nhanh tích vô hướng theo tọa độ!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho $\lvert \vec{u} \rvert = 4$, $\lvert \vec{v} \rvert = 5$ và $(\vec{u}, \vec{v}) = 120^\circ$. Tính $\vec{u} \cdot \vec{v}$.

<details markdown="1">
<summary>Đáp án</summary>

$\vec{u} \cdot \vec{v} = 4 \cdot 5 \cdot \cos 120^\circ = 20 \cdot \left(-\dfrac{1}{2}\right) = -10$.

</details>

**Bài tập 2 (Thông hiểu).** Cho hình vuông $ABCD$ cạnh $a$. Tính $\overrightarrow{AB} \cdot \overrightarrow{BD}$.

<details markdown="1">
<summary>Đáp án</summary>

$\overrightarrow{AB} \cdot \overrightarrow{BD} = -\overrightarrow{BA} \cdot \overrightarrow{BD} = - a \cdot a\sqrt{2} \cdot \cos 45^\circ = -a^2\sqrt{2} \cdot \dfrac{\sqrt{2}}{2} = -a^2$.

</details>

**Bài tập 3 (Vận dụng).** Một lực $\vec{F}$ có độ lớn $50\text{ N}$ kéo một vật trượt thẳng một đoạn $20\text{ m}$ theo hướng hợp với hướng của lực một góc $30^\circ$. Tính công cơ học $A$ do lực $\vec{F}$ sinh ra (làm tròn đến đơn vị Jun).

<details markdown="1">
<summary>Đáp án</summary>

$A = \vec{F} \cdot \vec{d} = 50 \cdot 20 \cdot \cos 30^\circ = 1\,000 \cdot \dfrac{\sqrt{3}}{2} = 500\sqrt{3} \approx 866\text{ J}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Trước khi đọc góc $(\vec{a}, \vec{b}) \in [0^\circ; 180^\circ]$, luôn đưa hai vector về **chung điểm đầu**.
- **Tích vô hướng:** $\vec{a} \cdot \vec{b} = \lvert \vec{a} \rvert \cdot \lvert \vec{b} \rvert \cdot \cos(\vec{a}, \vec{b})$ (là một số thực).
- **Vuông góc:** $\vec{a} \perp \vec{b} \iff \vec{a} \cdot \vec{b} = 0$.
- **Bình phương vô hướng:** $\vec{a}^2 = \lvert \vec{a} \rvert^2$, kết hợp tính chất phân phối giúp tính độ dài đoạn thẳng và chứng minh vuông góc rất hiệu quả.

</div>
