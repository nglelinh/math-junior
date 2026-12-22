---
layout: post
title: "Tổng và hiệu của hai vector"
chapter: '37'
order: 2
lang: vi
categories:
- chapter37
lesson_type: required
excerpt: "Quy tắc ba điểm (nối đuôi), quy tắc hình bình hành, tính chất phép cộng, vector đối và quy tắc hiệu hai vector."
---

Đi bộ $3\text{ km}$ về hướng Đông rồi rẽ $4\text{ km}$ về hướng Bắc, bạn không cách điểm xuất phát $7\text{ km}$ mà chỉ cách $5\text{ km}$ theo đường chim bay! Cộng hai vector dịch chuyển không phải là cộng độ dài thông thường mà là **nối đuôi hai mũi tên** — hoặc dùng **quy tắc hình bình hành** khi hai lực kéo cùng tác dụng vào một vật.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- thực hiện phép cộng hai vector bằng **quy tắc ba điểm** ($\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}$) và **quy tắc hình bình hành**;
- vận dụng các tính chất giao hoán, kết hợp và tính chất của **vector-không** để rút gọn biểu thức vector;
- nhận biết **vector đối** ($-\vec{a}$), sử dụng **quy tắc hiệu** ($\overrightarrow{OB} - \overrightarrow{OA} = \overrightarrow{AB}$) và các hệ thức **trung điểm**, **trọng tâm**;
- tính độ dài của tổng/hiệu vector và hợp lực trong các bài toán hình học và vật lí.

</div>

## Bài toán mở đầu

Một chiếc thuyền máy chạy ngang qua một dòng sông từ bờ Tây sang bờ Đông với vận tốc $4\text{ m/s}$, đồng thời dòng nước chảy xiết từ Bắc xuống Nam với vận tốc $3\text{ m/s}$. Người lái thuyền giữ mũi thuyền vuông góc với bờ sông, nhưng người đứng trên bờ lại thấy chiếc thuyền trôi chéo xuống hạ lưu.

Rõ ràng tổng quãng đường trôi của thuyền sau mỗi giây không phải $4 + 3 = 7\text{ m}$, mà là độ dài đường chéo của một hình chữ nhật có hai cạnh $4\text{ m}$ và $3\text{ m}$. Làm thế nào để toán học định nghĩa phép **cộng** và phép **trừ** cho các mũi tên có hướng này sao cho vẫn giữ được các quy tắc đại số quen thuộc như giao hoán và kết hợp?

**Câu hỏi:** Phép cộng hai vector được thực hiện theo quy tắc hình học nào, và phép trừ $\vec{a} - \vec{b}$ có liên quan gì đến việc "nối từ ngọn của $\vec{b}$ tới ngọn của $\vec{a}$"?

## Trực giác và Khám phá

Hãy nghĩ về hai cách tự nhiên nhất để tổng hợp hai vector $\vec{a}$ và $\vec{b}$:

1. **Quy tắc nối đuôi (chuyển động liên tiếp):** Nếu bạn đi từ $A$ đến $B$ (vector $\overrightarrow{AB}$), rồi từ $B$ đi tiếp đến $C$ (vector $\overrightarrow{BC}$), thì kết quả cuối cùng của cả hành trình là bạn đã dịch chuyển từ $A$ đến $C$ (vector $\overrightarrow{AC}$). Điểm trung gian $B$ bị "triệt tiêu" khi nối đuôi: $\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}$. Đây chính là **quy tắc ba điểm**.
2. **Quy tắc hình bình hành (hai lực đồng quy):** Khi hai sợi dây cùng kéo một chiếc hộp đặt tại $A$ theo hai vector $\overrightarrow{AB}$ và $\overrightarrow{AD}$, ta không thể nối đuôi trực tiếp vì cả hai cùng xuất phát từ $A$. Nhưng vì vector có tính tự do vị trí, ta chỉ cần "dời" $\overrightarrow{AD}$ sang cạnh đối $\overrightarrow{BC}$ của hình bình hành $ABCD$; lúc này nối đuôi $\overrightarrow{AB} + \overrightarrow{BC}$ cho đúng đường chéo $\overrightarrow{AC}$!
3. **Bản chất của phép trừ (Quy tắc hiệu chung gốc):** Để trừ $\vec{b}$ khỏi $\vec{a}$, ta cộng với vector đối $-\vec{b}$ (quay ngược mũi tên $\vec{b}$ lại). Nếu đưa cả hai vector về **chung gốc $O$** ($\vec{a} = \overrightarrow{OB}, \vec{b} = \overrightarrow{OA}$), thì $\overrightarrow{OB} - \overrightarrow{OA} = \overrightarrow{AO} + \overrightarrow{OB} = \overrightarrow{AB}$ — mũi tên hiệu đi từ **điểm cuối của vector bị trừ ($A$) đến điểm cuối của vector trừ ($B$)** (ngược thứ tự chữ cái!).

Hãy kéo thả đầu mũi tên của hai vector $\vec{u}$ (xanh dương) và $\vec{v}$ (xanh lục) trong mô hình tương tác dưới đây để quan sát hợp vector $\vec{u} + \vec{v}$ (màu đỏ) tạo thành đường chéo của hình bình hành:

{% include interactive-frame.html path="interactives/chapter37/vector-playground.html" title="Minh hoạ: Cộng vectơ theo quy tắc hình bình hành" description="Kéo thả hai vectơ u, v để quan sát tổng u + v và tích vô hướng u · v." height="450px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Quy tắc ba điểm và quy tắc hình bình hành).**
1. **Quy tắc ba điểm (cộng nối đuôi):** Với ba điểm $A, B, C$ bất kì trên mặt phẳng, ta luôn có:
   $$\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}.$$
2. **Quy tắc hình bình hành:** Nếu $ABCD$ là hình bình hành thì:
   $$\overrightarrow{AB} + \overrightarrow{AD} = \overrightarrow{AC}.$$
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter37/37_02_tong_vecto.svg' | relative_url }}" alt="Quy tắc ba điểm và quy tắc hình bình hành" style="max-width:450px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

Phép cộng vector có đầy đủ các tính chất đại số tương tự phép cộng số thực:
- **Giao hoán:** $\vec{a} + \vec{b} = \vec{b} + \vec{a}$.
- **Kết hợp:** $(\vec{a} + \vec{b}) + \vec{c} = \vec{a} + (\vec{b} + \vec{c})$.
- **Tính chất của vector-không:** $\vec{a} + \vec{0} = \vec{0} + \vec{a} = \vec{a}$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Vector đối và hiệu của hai vector).**
- Vector có cùng độ dài và **ngược hướng** với $\vec{a}$ được gọi là **vector đối** của $\vec{a}$, kí hiệu $-\vec{a}$. Đặc biệt: vector đối của $\overrightarrow{AB}$ là $\overrightarrow{BA}$ (tức $-\overrightarrow{AB} = \overrightarrow{BA}$), và $\vec{a} + (-\vec{a}) = \vec{0}$.
- **Hiệu của hai vector** $\vec{a}$ và $\vec{b}$ là tổng của $\vec{a}$ với vector đối của $\vec{b}$: $\vec{a} - \vec{b} = \vec{a} + (-\vec{b})$.
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 2 (Quy tắc hiệu chung gốc).**
Với ba điểm $O, A, B$ bất kì, ta luôn có:

$$\overrightarrow{OB} - \overrightarrow{OA} = \overrightarrow{AB}.$$
</div>

Hai hệ thức đặc trưng của **trung điểm** và **trọng tâm tam giác**:
- $I$ là **trung điểm** của đoạn thẳng $AB \iff \overrightarrow{IA} + \overrightarrow{IB} = \vec{0}$.
- $G$ là **trọng tâm** của $\triangle ABC \iff \overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} = \vec{0}$.

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

- **Ngược thứ tự chữ cái trong quy tắc hiệu:** $\overrightarrow{OB} - \overrightarrow{OA} = \overrightarrow{AB}$ (chứ không phải $\overrightarrow{BA}$!). Mẹo kiểm tra nhanh: chuyển vế thành $\overrightarrow{OA} + \overrightarrow{AB} = \overrightarrow{OB}$ (đúng quy tắc nối đuôi!).
- **Nhầm lẫn độ dài tổng với tổng độ dài:** Nói chung $\lvert \vec{a} + \vec{b} \rvert \neq \lvert \vec{a} \rvert + \lvert \vec{b} \rvert$. Bất đẳng thức tam giác cho ta $\lvert \vec{a} + \vec{b} \rvert \le \lvert \vec{a} \rvert + \lvert \vec{b} \rvert$ (dấu bằng chỉ xảy ra khi $\vec{a}, \vec{b}$ cùng hướng).
- **Dùng quy tắc hình bình hành khi hai vector chưa chung gốc:** Để áp dụng quy tắc hình bình hành cho $\overrightarrow{AB} + \overrightarrow{CD}$, phải thay thế bằng vector bằng nhau để chúng có **cùng điểm đầu** trước.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính độ dài tổng và hiệu hai vector trong hình vuông).** Cho hình vuông $ABCD$ cạnh $a$. Tính $\lvert \overrightarrow{AB} + \overrightarrow{AD} \rvert$ và $\lvert \overrightarrow{AB} - \overrightarrow{AD} \rvert$.

**Lời giải.**
- Theo quy tắc hình bình hành trong hình vuông $ABCD$: $\overrightarrow{AB} + \overrightarrow{AD} = \overrightarrow{AC}$.
  Do đó: $\lvert \overrightarrow{AB} + \overrightarrow{AD} \rvert = \lvert \overrightarrow{AC} \rvert = AC = a\sqrt{2}$.
- Theo quy tắc hiệu chung gốc $A$: $\overrightarrow{AB} - \overrightarrow{AD} = \overrightarrow{DB}$.
  Do đó: $\lvert \overrightarrow{AB} - \overrightarrow{AD} \rvert = \lvert \overrightarrow{DB} \rvert = DB = a\sqrt{2}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính độ dài tổng hai vector trong tam giác đều).** Cho tam giác đều $ABC$ cạnh $a$. Tính độ dài của vector $\overrightarrow{AB} + \overrightarrow{AC}$.

**Lời giải.**
Dựng hình bình hành $ABDC$ (lúc này $ABDC$ là hình thoi cạnh $a$). Theo quy tắc hình bình hành:

$$\overrightarrow{AB} + \overrightarrow{AC} = \overrightarrow{AD}.$$

Gọi $M$ là giao điểm hai đường chéo $AD$ và $BC$, khi đó $M$ là trung điểm $BC$ và $AM \perp BC$. Trong tam giác đều $ABC$ cạnh $a$, đường cao $AM = \dfrac{a\sqrt{3}}{2}$, nên đường chéo $AD = 2AM = a\sqrt{3}$.
Vậy $\lvert \overrightarrow{AB} + \overrightarrow{AC} \rvert = \lvert \overrightarrow{AD} \rvert = a\sqrt{3}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Rút gọn và chứng minh đẳng thức vector).** Cho $5$ điểm $A, B, C, D, E$ bất kì. Chứng minh rằng:

$$\overrightarrow{AB} + \overrightarrow{CD} + \overrightarrow{EA} = \overrightarrow{CB} + \overrightarrow{ED}.$$

**Lời giải.**
Biến đổi vế trái (VT) bằng tính chất giao hoán, kết hợp và quy tắc ba điểm (nhóm $\overrightarrow{EA}$ với $\overrightarrow{AB}$):

$$\text{VT} = (\overrightarrow{EA} + \overrightarrow{AB}) + \overrightarrow{CD} = \overrightarrow{EB} + \overrightarrow{CD}.$$

Chèn điểm $D$ vào $\overrightarrow{EB}$ và điểm $B$ vào $\overrightarrow{CD}$ (hoặc biến đổi vế phải):

$$\text{VT} = (\overrightarrow{ED} + \overrightarrow{DB}) + (\overrightarrow{CB} + \overrightarrow{BD}) = \overrightarrow{ED} + \overrightarrow{CB} + (\overrightarrow{DB} + \overrightarrow{BD}) = \overrightarrow{CB} + \overrightarrow{ED} + \vec{0} = \text{VP}.$$

Vậy đẳng thức được chứng minh.
</div>

## Ứng dụng

Phép cộng và hiệu vector là ngôn ngữ chuẩn để phân tích chuyển động và cân bằng lực trong Vật lí:

1. **Thuyền vượt sông:** Một chiếc thuyền máy chạy vuông góc với bờ sông với vận tốc $\vec{v}_1$ có độ lớn $4\text{ m/s}$, nước sông chảy dọc theo bờ với vận tốc $\vec{v}_2$ có độ lớn $3\text{ m/s}$. Vector vận tốc thực của thuyền đối với bờ là $\vec{v} = \vec{v}_1 + \vec{v}_2$. Vì $\vec{v}_1 \perp \vec{v}_2$, theo quy tắc hình bình hành (lúc này là hình chữ nhật), độ lớn vận tốc thực của thuyền là:
   $$\lvert \vec{v} \rvert = \sqrt{4^2 + 3^2} = 5\text{ m/s}.$$
2. **Cân bằng của chất điểm:** Khi hai lực vuông góc $\vec{F}_1$ ($60\text{ N}$) và $\vec{F}_2$ ($80\text{ N}$) cùng kéo một vật, hợp lực $\vec{F}_1 + \vec{F}_2$ có độ lớn $\sqrt{60^2 + 80^2} = 100\text{ N}$. Để giữ vật đứng yên cân bằng ($\vec{F}_1 + \vec{F}_2 + \vec{F}_3 = \vec{0}$), ta cần tác dụng thêm lực thứ ba $\vec{F}_3 = -(\vec{F}_1 + \vec{F}_2)$ có cường độ $100\text{ N}$ theo hướng ngược lại.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Rút gọn các biểu thức vector sau:
   a) $\overrightarrow{MN} + \overrightarrow{PQ} + \overrightarrow{NP} + \overrightarrow{QR}$
   b) $\overrightarrow{AB} - \overrightarrow{AC} + \overrightarrow{BC}$

<details markdown="1">
<summary>Đáp án</summary>

a) Sắp xếp nối đuôi: $(\overrightarrow{MN} + \overrightarrow{NP}) + (\overrightarrow{PQ} + \overrightarrow{QR}) = \overrightarrow{MP} + \overrightarrow{PR} = \overrightarrow{MR}$.

b) Dùng quy tắc hiệu: $\overrightarrow{AB} - \overrightarrow{AC} = \overrightarrow{CB}$, suy ra $(\overrightarrow{AB} - \overrightarrow{AC}) + \overrightarrow{BC} = \overrightarrow{CB} + \overrightarrow{BC} = \overrightarrow{CC} = \vec{0}$.

</details>

2. Cho $\triangle ABC$ vuông tại $A$ có $AB = 6\text{ cm}, AC = 8\text{ cm}$. Tính $\lvert \overrightarrow{AB} - \overrightarrow{AC} \rvert$ và $\lvert \overrightarrow{AB} + \overrightarrow{AC} \rvert$.

<details markdown="1">
<summary>Đáp án</summary>

- $\lvert \overrightarrow{AB} - \overrightarrow{AC} \rvert = \lvert \overrightarrow{CB} \rvert = BC = \sqrt{6^2 + 8^2} = 10\text{ cm}$.
- Dựng hình chữ nhật $ABDC$: $\lvert \overrightarrow{AB} + \overrightarrow{AC} \rvert = \lvert \overrightarrow{AD} \rvert = AD = BC = 10\text{ cm}$.

</details>

### Bậc 2: Hiểu khái niệm

3. Cho hai vector $\vec{a}, \vec{b}$ có $\lvert \vec{a} \rvert = 5$ và $\lvert \vec{b} \rvert = 3$. Giá trị lớn nhất và nhỏ nhất có thể của $\lvert \vec{a} + \vec{b} \rvert$ là bao nhiêu, đạt được khi nào?

<details markdown="1">
<summary>Đáp án</summary>

Ta luôn có $\big\lvert \lvert \vec{a} \rvert - \lvert \vec{b} \rvert \big\rvert \le \lvert \vec{a} + \vec{b} \rvert \le \lvert \vec{a} \rvert + \lvert \vec{b} \rvert$, tức là $2 \le \lvert \vec{a} + \vec{b} \rvert \le 8$.
- Giá trị lớn nhất bằng $8$ đạt được khi $\vec{a}$ và $\vec{b}$ **cùng hướng**.
- Giá trị nhỏ nhất bằng $2$ đạt được khi $\vec{a}$ và $\vec{b}$ **ngược hướng**.

</details>

4. Với điều kiện nào của tam giác $ABC$ thì đẳng thức $\lvert \overrightarrow{AB} + \overrightarrow{AC} \rvert = \lvert \overrightarrow{AB} - \overrightarrow{AC} \rvert$ xảy ra?

<details markdown="1">
<summary>Đáp án</summary>

Dựng hình bình hành $ABDC$. Khi đó $\overrightarrow{AB} + \overrightarrow{AC} = \overrightarrow{AD}$ và $\overrightarrow{AB} - \overrightarrow{AC} = \overrightarrow{CB}$.
Đẳng thức $\lvert \overrightarrow{AD} \rvert = \lvert \overrightarrow{CB} \rvert$ có nghĩa là hình bình hành $ABDC$ có hai đường chéo $AD$ và $BC$ bằng nhau, tức là $ABDC$ là **hình chữ nhật**, suy ra $\widehat{BAC} = 90^\circ$ ($\triangle ABC$ **vuông tại $A$**).

</details>

![Minh họa Bậc 1 & Bậc 2: Tổng hiệu vector trong tam giác vuông và cực trị |a + b|]({{ site.baseurl }}/public/images/chapter37/ex_37_02_b1_b2_sum_diff.svg)

### Bậc 3: Phân tích và Chứng minh

5. Cho $\triangle ABC$ có trọng tâm $G$, gọi $I$ là trung điểm của cạnh $BC$. Chứng minh rằng $\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} = \vec{0}$ (gợi ý: dựng hình bình hành $BGCD$).

<details markdown="1">
<summary>Đáp án</summary>

Dựng hình bình hành $BGCD$. Vì $I$ là trung điểm đường chéo $BC$ nên $I$ cũng là trung điểm đường chéo $GD$, suy ra $A, G, I, D$ thẳng hàng.
Theo tính chất trọng tâm, $GA = 2GI = GD$. Mà hai vector $\overrightarrow{GA}$ và $\overrightarrow{GD}$ ngược hướng nhau nên $\overrightarrow{GD} = -\overrightarrow{GA}$.
Theo quy tắc hình bình hành: $\overrightarrow{GB} + \overrightarrow{GC} = \overrightarrow{GD} = -\overrightarrow{GA} \implies \overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} = \vec{0}$.

</details>

6. Cho hình bình hành $ABCD$ có tâm $O$ và một điểm $M$ tùy ý. Chứng minh rằng:
   $$\overrightarrow{MA} + \overrightarrow{MC} = \overrightarrow{MB} + \overrightarrow{MD}.$$

<details markdown="1">
<summary>Đáp án</summary>

Biến đổi hiệu hai vế:
$(\overrightarrow{MA} + \overrightarrow{MC}) - (\overrightarrow{MB} + \overrightarrow{MD}) = (\overrightarrow{MA} - \overrightarrow{MB}) + (\overrightarrow{MC} - \overrightarrow{MD}) = \overrightarrow{BA} + \overrightarrow{DC}$.
Vì $ABCD$ là hình bình hành nên $\overrightarrow{AB} = \overrightarrow{DC} \implies \overrightarrow{BA} + \overrightarrow{DC} = -\overrightarrow{AB} + \overrightarrow{AB} = \vec{0}$.
Vậy $\overrightarrow{MA} + \overrightarrow{MC} = \overrightarrow{MB} + \overrightarrow{MD}$.

</details>

![Minh họa Bậc 3 & Bậc 5: Dựng hình bình hành BGCD chứng minh trọng tâm và vòng gấp khúc khép kín]({{ site.baseurl }}/public/images/chapter37/ex_37_02_b3_centroid_para.svg)

### Bậc 4: So sánh và Tư duy phản biện

7. Khi chứng minh $\overrightarrow{AB} + \overrightarrow{CD} = \overrightarrow{AD} + \overrightarrow{CB}$, bạn Hùng chuyển vế để dùng quy tắc hiệu ($\overrightarrow{AB} - \overrightarrow{AD} = \overrightarrow{DB}$), còn bạn Mai giữ nguyên vế trái rồi chèn điểm $D$ vào $\overrightarrow{AB}$ ($\overrightarrow{AB} = \overrightarrow{AD} + \overrightarrow{DB}$) và chèn điểm $B$ vào $\overrightarrow{CD}$. So sánh hai cách tiếp cận này khi gặp biểu thức có nhiều vector hơn (ví dụ $6$ vector).

<details markdown="1">
<summary>Đáp án</summary>

Cả hai cách đều đúng, nhưng **chuyển vế kết hợp quy tắc hiệu (như bạn Hùng)** hoặc **chuyển tất cả sang một vế để chứng minh tổng bằng $\vec{0}$** thường nhanh và ít phải "đoán điểm chèn" hơn khi biểu thức dài. Khi chuyển vế và ghép cặp chung gốc (hoặc ghép cặp nối đuôi), các điểm trung gian tự động lộ ra mà không cần thử sai.

</details>

8. Nếu hai lực $\vec{F}_1$ và $\vec{F}_2$ đều khác $\vec{0}$ cùng tác dụng vào một vật và hợp với nhau một góc $120^\circ$, hỏi có khi nào hợp lực $\vec{F}_1 + \vec{F}_2$ có cường độ **nhỏ hơn** cường độ của từng lực thành phần không? Thử lấy ví dụ với $\lvert \vec{F}_1 \rvert = \lvert \vec{F}_2 \rvert = 50\text{ N}$.

<details markdown="1">
<summary>Đáp án</summary>

Với $\lvert \vec{F}_1 \rvert = \lvert \vec{F}_2 \rvert = 50\text{ N}$ và góc $120^\circ$: hình bình hành tạo bởi hai lực là hình thoi gồm hai tam giác đều ghép lại, nên đường chéo nối hai đỉnh có góc $120^\circ$ bằng đúng cạnh hình thoi: $\lvert \vec{F}_1 + \vec{F}_2 \rvert = 50\text{ N}$ (bằng đúng lực thành phần). Nếu góc giữa hai lực **lớn hơn $120^\circ$** (tới gần $180^\circ$), hợp lực sẽ **nhỏ hơn** hẳn từng lực thành phần (và bằng $0$ khi góc là $180^\circ$).

</details>

![Minh họa Bậc 4 & Luyện tập thêm: Hợp lực của hai lực bằng nhau góc 120° và góc 60°]({{ site.baseurl }}/public/images/chapter37/ex_37_02_b4_lt_forces.svg)

### Bậc 5: Khám phá mở rộng

9. Trong không gian 3 chiều (ví dụ xét một hình hộp chữ nhật $ABCD.A'B'C'D'$), nếu ta cộng ba vector xuất phát từ cùng một đỉnh dọc theo ba cạnh $\overrightarrow{AB} + \overrightarrow{AD} + \overrightarrow{AA'}$, kết quả sẽ là vector nào? (Gợi ý: thử áp dụng quy tắc hình bình hành hai lần liên tiếp!)

10. Trên mặt phẳng, nếu bạn đi theo một đường gấp khúc khép kín gồm $n$ đoạn $A_1 \to A_2 \to A_3 \to \dots \to A_n \to A_1$, tổng các vector dịch chuyển $\overrightarrow{A_1A_2} + \overrightarrow{A_2A_3} + \dots + \overrightarrow{A_nA_1}$ bằng bao nhiêu? Kết quả này liên hệ gì với việc kiểm tra sai số khép vòng trong đo đạc trắc địa?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Rút gọn biểu thức: $\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CD}$.

<details markdown="1">
<summary>Đáp án</summary>

$(\overrightarrow{AB} + \overrightarrow{BC}) + \overrightarrow{CD} = \overrightarrow{AC} + \overrightarrow{CD} = \overrightarrow{AD}$.

</details>

**Bài tập 2 (Thông hiểu).** Cho $4$ điểm $A, B, C, D$ bất kì. Chứng minh: $\overrightarrow{AB} + \overrightarrow{CD} = \overrightarrow{AD} + \overrightarrow{CB}$.

<details markdown="1">
<summary>Đáp án</summary>

Chuyển vế hoặc dùng quy tắc hiệu:
$\overrightarrow{AB} - \overrightarrow{AD} = \overrightarrow{DB}$, và $\overrightarrow{CB} - \overrightarrow{CD} = \overrightarrow{DB}$.
Vì $\overrightarrow{AB} - \overrightarrow{AD} = \overrightarrow{CB} - \overrightarrow{CD}$, chuyển vế suy ra $\overrightarrow{AB} + \overrightarrow{CD} = \overrightarrow{AD} + \overrightarrow{CB}$.

</details>

**Bài tập 3 (Vận dụng).** Hai lực $\vec{F}_1, \vec{F}_2$ cùng tác dụng vào một chất điểm $O$, có cường độ đều bằng $30\text{ N}$ và hợp với nhau một góc $60^\circ$. Tính cường độ của hợp lực $\vec{F} = \vec{F}_1 + \vec{F}_2$.

<details markdown="1">
<summary>Đáp án</summary>

Dựng hình bình hành $OACB$ với $\overrightarrow{OA} = \vec{F}_1, \overrightarrow{OB} = \vec{F}_2$. Vì $OA = OB = 30$ và $\widehat{AOB} = 60^\circ$ nên $OACB$ là hình thoi, $\triangle OAB$ là tam giác đều cạnh $30$.
Đường chéo $OC = 2 \cdot \dfrac{30\sqrt{3}}{2} = 30\sqrt{3} \approx 51{,}96\text{ N}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Quy tắc ba điểm (nối đuôi):** $\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}$.
- **Quy tắc hình bình hành:** $ABCD$ là hình bình hành $\implies \overrightarrow{AB} + \overrightarrow{AD} = \overrightarrow{AC}$.
- **Quy tắc hiệu chung gốc:** $\overrightarrow{OB} - \overrightarrow{OA} = \overrightarrow{AB}$ (từ điểm cuối sau tới điểm cuối trước).
- **Trung điểm & Trọng tâm:** $\overrightarrow{IA} + \overrightarrow{IB} = \vec{0}$ ($I$ trung điểm $AB$); $\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} = \vec{0}$ ($G$ trọng tâm $\triangle ABC$).

</div>
