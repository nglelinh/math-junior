---
layout: post
title: "Định lí cosin, định lí sin và diện tích tam giác"
chapter: '36'
order: 2
lang: vi
categories:
- chapter36
lesson_type: required
excerpt: "Phát biểu và áp dụng định lí cosin (mở rộng Pythagore), định lí sin và năm công thức tính diện tích tam giác thường."
---

Định lí Pythagore $a^2 = b^2 + c^2$ chỉ đúng cho tam giác vuông. Vậy với một tam giác **bất kì** có góc $A$ nhọn hoặc tù, cạnh $a$ đối diện liên hệ thế nào với $b, c$? Câu trả lời nằm ở **định lí cosin** — mở rộng trực tiếp của Pythagore thêm một số hạng điều chỉnh $-2bc\cos A$!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- áp dụng **định lí cosin** để tính cạnh thứ ba (khi biết $2$ cạnh và góc xen giữa) hoặc tính góc (khi biết $3$ cạnh);
- áp dụng **định lí sin** để tính cạnh, góc và bán kính đường tròn ngoại tiếp $R$;
- sử dụng linh hoạt năm công thức tính **diện tích tam giác** (đặc biệt là $S = \dfrac{1}{2}ab\sin C$ và công thức Heron).

</div>

## Bài toán mở đầu

Một máy bay cất cánh từ sân bay $A$, bay thẳng $800\text{ km}$ đến điểm chuyển hướng $C$, sau đó đổi hướng lệch đi $60^\circ$ (tạo góc $\widehat{ACB} = 120^\circ$ với chặng đầu) và bay thẳng tiếp $500\text{ km}$ tới sân bay $B$.

Rõ ràng $\triangle ABC$ không phải là tam giác vuông, nên ta không thể bấm thẳng $AB = \sqrt{800^2 + 500^2}$. Góc $120^\circ$ đã làm cho hai chặng bay "duỗi rộng" ra hơn so với góc $90^\circ$, khiến khoảng cách đường chim bay $AB$ phải lớn hơn nhiều so với trường hợp vuông góc.

**Câu hỏi:** Ta cần cộng thêm (hoặc trừ bớt) một lượng chính xác bằng bao nhiêu vào $b^2 + c^2$ để tìm đúng $a^2$ trong mọi tam giác thường? Và khi biết các góc cùng cạnh đối diện, tỉ số giữa cạnh và $\sin$ góc đối liên hệ gì với đường tròn ngoại tiếp tam giác?

## Trực giác và Khám phá

Hãy quan sát phần hiệu chỉnh $-2bc\cos A$ trong **định lí cosin** $a^2 = b^2 + c^2 - 2bc\cos A$:
- **Khi $\widehat{A} < 90^\circ$ (góc nhọn):** $\cos A > 0$ nên $-2bc\cos A < 0$, làm cho $a^2 < b^2 + c^2$ (hai cạnh $b, c$ khép lại gần nhau hơn nên cạnh đối $a$ ngắn đi).
- **Khi $\widehat{A} = 90^\circ$ (góc vuông):** $\cos 90^\circ = 0$, phần hiệu chỉnh biến mất và ta thu lại đúng định lí Pythagore $a^2 = b^2 + c^2$!
- **Khi $\widehat{A} > 90^\circ$ (góc tù):** $\cos A < 0$, nên $-2bc\cos A > 0$ (trừ đi số âm thành cộng thêm!), làm cho $a^2 > b^2 + c^2$ (hai cạnh mở rộng ra nên cạnh đối $a$ dài hơn).

Còn **định lí sin** $\dfrac{a}{\sin A} = 2R$ thì sao? Hãy tưởng tượng $\triangle ABC$ nội tiếp đường tròn tâm $O$ bán kính $R$. Nếu ta giữ nguyên hai điểm $B, C$ (tức giữ nguyên cạnh $a$) và di chuyển đỉnh $A$ trên cung tròn đến vị trí $A'$ sao cho $BA'$ là đường kính ($BA' = 2R$), thì tam giác $BA'C$ vuông tại $C$ và $\widehat{A'} = \widehat{A}$ (hoặc bù nhau), suy ra $\sin A = \sin A' = \dfrac{a}{2R} \implies \dfrac{a}{\sin A} = 2R$!

Hãy kéo tự do $3$ đỉnh $A, B, C$ trong hình vẽ tương tác dưới đây để kiểm chứng trực tiếp định lí Cosin, định lí Sin và các công thức diện tích:

{% include interactive-frame.html path="interactives/chapter36/triangle-solver.html" title="Minh hoạ: Giải tam giác" description="Kéo các đỉnh A, B, C để theo dõi định lí Cosin, Sin và công thức diện tích." height="280px" %}

## Định nghĩa và Kết quả chính

Trong toàn bộ mục này, xét $\triangle ABC$ có độ dài các cạnh $BC = a$, $AC = b$, $AB = c$; đường cao $h_a$ ứng với cạnh $a$; bán kính đường tròn ngoại tiếp $R$, bán kính đường tròn nội tiếp $r$, và nửa chu vi $p = \dfrac{a + b + c}{2}$.

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Định lí Cosin).** Trong tam giác $ABC$ bất kì:

$$a^2 = b^2 + c^2 - 2bc\cos A, \qquad b^2 = a^2 + c^2 - 2ac\cos B, \qquad c^2 = a^2 + b^2 - 2ab\cos C.$$

**Hệ quả (Tính góc từ ba cạnh):**

$$\cos A = \dfrac{b^2 + c^2 - a^2}{2bc}, \qquad \cos B = \dfrac{a^2 + c^2 - b^2}{2ac}, \qquad \cos C = \dfrac{a^2 + b^2 - c^2}{2ab}.$$
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter36/36_02_cosin_sin.svg' | relative_url }}" alt="Định lí Cosin và Định lí Sin trong tam giác" style="max-width:410px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-theorem" markdown="1">
**Định lí 2 (Định lí Sin).** Trong tam giác $ABC$ bất kì:

$$\dfrac{a}{\sin A} = \dfrac{b}{\sin B} = \dfrac{c}{\sin C} = 2R.$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 3 (Năm công thức tính diện tích tam giác).** Diện tích $S$ của $\triangle ABC$ được tính bằng một trong năm công thức sau:
1. $S = \dfrac{1}{2}a h_a = \dfrac{1}{2}b h_b = \dfrac{1}{2}c h_c$;
2. $S = \dfrac{1}{2}bc\sin A = \dfrac{1}{2}ca\sin B = \dfrac{1}{2}ab\sin C$;
3. $S = \dfrac{abc}{4R}$;
4. $S = pr$;
5. **Công thức Heron:** $S = \sqrt{p(p - a)(p - b)(p - c)}$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp cần tránh.**
1. **Nhầm dấu trong $-2bc\cos A$ khi góc $A$ tù:** Vì $\cos 120^\circ = -\dfrac{1}{2} < 0$, nên $-2bc\cos 120^\circ = +bc$ (dấu cộng!), đừng vô tình trừ đi $bc$.
2. **Bẫy hai nghiệm khi tìm góc bằng định lí Sin:** Nếu dùng định lí Sin tính được $\sin B = \dfrac{1}{2}$, có tới **hai** góc trong $(0^\circ; 180^\circ)$ thỏa mãn là $B = 30^\circ$ và $B = 150^\circ$. Hãy luôn kiểm tra điều kiện tổng hai góc $< 180^\circ$ và quy tắc "cạnh lớn hơn đối diện góc lớn hơn" (hoặc ưu tiên dùng định lí Cosin vì $\cos B$ xác định **duy nhất** góc $B$).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính cạnh và diện tích khi biết hai cạnh và góc xen giữa).** Cho $\triangle ABC$ có $b = 8, c = 5$ và $\widehat{A} = 60^\circ$. Tính cạnh $a$ và diện tích $S$.

*Lời giải.*
- Áp dụng định lí Cosin:

  $$a^2 = b^2 + c^2 - 2bc\cos A = 8^2 + 5^2 - 2 \cdot 8 \cdot 5 \cdot \cos 60^\circ = 64 + 25 - 80 \cdot \dfrac{1}{2} = 49 \implies a = 7.$$

- Áp dụng công thức diện tích:

  $$S = \dfrac{1}{2} b c \sin A = \dfrac{1}{2} \cdot 8 \cdot 5 \cdot \sin 60^\circ = 20 \cdot \dfrac{\sqrt{3}}{2} = 10\sqrt{3}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính độ dài đường trung tuyến bằng định lí Cosin).** Cho $\triangle ABC$ có $a = 6, b = 5, c = 7$. Tính độ dài đường trung tuyến $m_a = AM$ xuất phát từ đỉnh $A$.

*Lời giải.*
- Trong $\triangle ABC$, áp dụng hệ quả định lí Cosin:

  $$\cos B = \dfrac{a^2 + c^2 - b^2}{2ac} = \dfrac{6^2 + 7^2 - 5^2}{2 \cdot 6 \cdot 7} = \dfrac{36 + 49 - 25}{84} = \dfrac{60}{84} = \dfrac{5}{7}.$$

- Xét $\triangle ABM$ với $BM = \dfrac{a}{2} = 3$, $AB = c = 7$. Áp dụng định lí Cosin:

  $$m_a^2 = AB^2 + BM^2 - 2 \cdot AB \cdot BM \cdot \cos B = 7^2 + 3^2 - 2 \cdot 7 \cdot 3 \cdot \dfrac{5}{7} = 49 + 9 - 30 = 28 \implies m_a = 2\sqrt{7}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tính diện tích và hai bán kính $R, r$).** Cho $\triangle ABC$ có ba cạnh $a = 13, b = 14, c = 15$. Tính diện tích $S$, bán kính đường tròn nội tiếp $r$ và bán kính đường tròn ngoại tiếp $R$.

*Lời giải.*
- Nửa chu vi: $p = \dfrac{13 + 14 + 15}{2} = 21$.
- Công thức Heron:

  $$S = \sqrt{21(21 - 13)(21 - 14)(21 - 15)} = \sqrt{21 \cdot 8 \cdot 7 \cdot 6} = \sqrt{7056} = 84.$$

- Bán kính nội tiếp: từ $S = pr \implies r = \dfrac{S}{p} = \dfrac{84}{21} = 4$.
- Bán kính ngoại tiếp: từ $S = \dfrac{abc}{4R} \implies R = \dfrac{abc}{4S} = \dfrac{13 \cdot 14 \cdot 15}{4 \cdot 84} = \dfrac{65}{8} = 8{,}125$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tam giác có góc tù).** Cho $\triangle ABC$ có $b = 4, c = 5$ và $\widehat{A} = 120^\circ$. Tính cạnh $a$ và đường cao $h_a$.

*Lời giải.*
- Áp dụng định lí Cosin (chú ý $\cos 120^\circ = -\dfrac{1}{2}$):

  $$a^2 = 4^2 + 5^2 - 2 \cdot 4 \cdot 5 \cdot \left(-\dfrac{1}{2}\right) = 16 + 25 + 20 = 61 \implies a = \sqrt{61}.$$

- Tính diện tích: $S = \dfrac{1}{2}bc\sin 120^\circ = \dfrac{1}{2} \cdot 4 \cdot 5 \cdot \dfrac{\sqrt{3}}{2} = 5\sqrt{3}$.
- Từ $S = \dfrac{1}{2} a h_a \implies h_a = \dfrac{2S}{a} = \dfrac{10\sqrt{3}}{\sqrt{61}} = \dfrac{10\sqrt{183}}{61}$.
</div>

## Ứng dụng

1. **Giải bài toán đường bay của máy bay ở phần mở đầu.** Với $CA = 800\text{ km}$, $CB = 500\text{ km}$ và $\widehat{ACB} = 120^\circ$:

   $$AB^2 = 800^2 + 500^2 - 2 \cdot 800 \cdot 500 \cdot \left(-\dfrac{1}{2}\right) = 640\,000 + 250\,000 + 400\,000 = 1\,290\,000.$$

   Vậy khoảng cách đường chim bay là $AB = \sqrt{1\,290\,000} \approx 1\,135{,}78\text{ km}$.

2. **Quy hoạch bồn hoa tam giác.** Một bồn hoa hình tam giác có ba cạnh $13\text{ m}, 14\text{ m}, 15\text{ m}$ (như Ví dụ 3). Để đặt một vòi phun nước ở tâm đường tròn ngoại tiếp bao trọn cả ba đỉnh, bán kính phủ tối thiểu phải là $R = 8{,}125\text{ m}$; còn nếu lát một lối đi tròn lớn nhất nằm hoàn toàn bên trong bồn hoa, bán kính tối đa là $r = 4\text{ m}$.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Cho $\triangle ABC$ có $a = 6, b = 10$ và $\widehat{C} = 60^\circ$. Tính cạnh $c$ và diện tích $S$.
2. Cho $\triangle ABC$ có $b = 12$ và $\widehat{B} = 45^\circ$. Tính bán kính đường tròn ngoại tiếp $R$.

![Minh họa Bậc 1: Định lí Cosin (c.g.c) và Định lí Sin với đường tròn ngoại tiếp]({{ site.baseurl }}/public/images/chapter36/ex_36_02_b1_cosin_sin.svg)

<details markdown="1">
<summary>Đáp án</summary>

1. $c^2 = 6^2 + 10^2 - 2 \cdot 6 \cdot 10 \cdot \cos 60^\circ = 36 + 100 - 60 = 76 \implies c = \sqrt{76} = 2\sqrt{19}$.
   $S = \dfrac{1}{2} \cdot 6 \cdot 10 \cdot \sin 60^\circ = 15\sqrt{3}$.
2. $2R = \dfrac{b}{\sin B} = \dfrac{12}{\frac{\sqrt{2}}{2}} = 12\sqrt{2} \implies R = 6\sqrt{2}$.

</details>

### Bậc 2: Hiểu khái niệm

1. Cho $\triangle ABC$ có $a^2 > b^2 + c^2$. Không cần tính số đo cụ thể, hãy cho biết góc $\widehat{A}$ là góc nhọn, góc vuông hay góc tù? Giải thích.
2. Từ định lí Sin $\dfrac{a}{\sin A} = \dfrac{b}{\sin B} = \dfrac{c}{\sin C} = 2R$, hãy chứng minh rằng tỉ số chu vi $a + b + c$ trên $\sin A + \sin B + \sin C$ cũng đúng bằng $2R$.

![Minh họa Bậc 2: Nhận dạng góc nhọn, vuông, tù bằng so sánh a² với b² + c²]({{ site.baseurl }}/public/images/chapter36/ex_36_02_b2_obtuse_check.svg)

<details markdown="1">
<summary>Đáp án</summary>

1. Vì $\cos A = \dfrac{b^2 + c^2 - a^2}{2bc}$ mà $a^2 > b^2 + c^2 \implies b^2 + c^2 - a^2 < 0$, nên $\cos A < 0$. Suy ra $\widehat{A}$ là **góc tù** ($90^\circ < \widehat{A} < 180^\circ$).
2. Vì $a = 2R\sin A$, $b = 2R\sin B$, $c = 2R\sin C$, cộng vế theo vế:

   $$a + b + c = 2R(\sin A + \sin B + \sin C) \implies \dfrac{a + b + c}{\sin A + \sin B + \sin C} = 2R.$$

</details>

### Bậc 3: Phân tích và Chứng minh

1. Chứng minh công thức đường trung tuyến tổng quát: $m_a^2 = \dfrac{2(b^2 + c^2) - a^2}{4}$.
2. Cho $\triangle ABC$ thỏa mãn $a\cos B = b\cos A$. Chứng minh $\triangle ABC$ là tam giác cân.

![Minh họa Bậc 3: Đường trung tuyến trong tam giác và tam giác cân từ a cos B = b cos A]({{ site.baseurl }}/public/images/chapter36/ex_36_02_b3_median_isosceles.svg)

<details markdown="1">
<summary>Đáp án</summary>

1. Áp dụng định lí Cosin trong $\triangle ABM$ ($BM = \dfrac{a}{2}$): $m_a^2 = c^2 + \dfrac{a^2}{4} - ac\cos B$.
   Thay $\cos B = \dfrac{a^2 + c^2 - b^2}{2ac}$:

   $$m_a^2 = c^2 + \dfrac{a^2}{4} - \dfrac{a^2 + c^2 - b^2}{2} = \dfrac{4c^2 + a^2 - 2a^2 - 2c^2 + 2b^2}{4} = \dfrac{2(b^2 + c^2) - a^2}{4}.$$

2. Thay hệ quả định lí Cosin vào $a\cos B = b\cos A$:

   $$a\cdot\dfrac{a^2 + c^2 - b^2}{2ac} = b\cdot\dfrac{b^2 + c^2 - a^2}{2bc} \iff a^2 + c^2 - b^2 = b^2 + c^2 - a^2 \iff 2a^2 = 2b^2 \iff a = b.$$

   Vậy $\triangle ABC$ cân tại $C$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

1. Để tính góc $\widehat{B}$ trong $\triangle ABC$ khi biết $a = 4\sqrt{3}, b = 4, \widehat{A} = 60^\circ$, bạn Nam dùng định lí Sin: $\sin B = \dfrac{b\sin A}{a} = \dfrac{4 \cdot \frac{\sqrt{3}}{2}}{4\sqrt{3}} = \dfrac{1}{2}$, rồi kết luận "có hai tam giác thỏa mãn ứng với $\widehat{B} = 30^\circ$ và $\widehat{B} = 150^\circ$". Bạn Nam kết luận đúng không? Vì sao?
2. Khi biết $3$ cạnh của một tam giác, giữa hai cách tính diện tích: (1) dùng hệ quả Cosin tìm $\cos A \to \sin A \to \dfrac{1}{2}bc\sin A$, và (2) dùng thẳng công thức Heron, khi nào cách (2) nhanh hơn và khi nào cách (1) lại tiện hơn?

![Minh họa Bậc 4: Kiểm tra điều kiện loại góc tù 150° khi dùng định lí Sin]({{ site.baseurl }}/public/images/chapter36/ex_36_02_b4_ssa_check.svg)

<details markdown="1">
<summary>Đáp án</summary>

1. **Sai!** Vì $\widehat{A} = 60^\circ$, nếu $\widehat{B} = 150^\circ$ thì $\widehat{A} + \widehat{B} = 210^\circ > 180^\circ$ (vô lí!). Hơn nữa $b = 4 < a = 4\sqrt{3}$ nên $\widehat{B} < \widehat{A} = 60^\circ$, buộc $\widehat{B} = 30^\circ$ duy nhất.
2. Nếu $3$ cạnh là số nguyên có tổng chẵn (như $5, 6, 7$ hay $13, 14, 15$), công thức Heron tính cực nhanh. Ngược lại, nếu $3$ cạnh chứa căn thức phức tạp (như $\sqrt{5}, \sqrt{7}, 2$), nửa chu vi $p$ rất lẻ nên tính $\cos A = \dfrac{b^2 + c^2 - a^2}{2bc}$ để khử căn bậc hai trước sẽ gọn hơn nhiều.

</details>

### Bậc 5: Khám phá mở rộng

1. Nếu giữ nguyên chu vi của một tam giác (chẳng hạn $a + b + c = 12$), theo công thức Heron, hình dạng tam giác nào (cân, vuông hay đều) sẽ cho **diện tích lớn nhất**? Hãy thử kiểm tra với bộ $(4; 4; 4)$ so với $(3; 4; 5)$ và $(2; 5; 5)$.
2. Trong thực tế, nếu dùng công thức Heron cho một tam giác rất dẹt (ví dụ $a = 1000, b = 1000, c = 0{,}01$), tại sao máy tính dễ bị sai số làm tròn khi tính $p - c$ hoặc $p - a$?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho $\triangle ABC$ có $a = 10$ và $\widehat{A} = 30^\circ$. Tính bán kính đường tròn ngoại tiếp $R$ của $\triangle ABC$.

<details>
<summary>Đáp án</summary>

$2R = \dfrac{a}{\sin A} = \dfrac{10}{\sin 30^\circ} = 20 \implies R = 10$.

</details>

![Minh họa Luyện tập thêm: Tam giác (5, 6, 7) tính diện tích Heron và tam giác (7, 8, 13) góc tù]({{ site.baseurl }}/public/images/chapter36/ex_36_02_lt_heron_obtuse.svg)

**Bài tập 2 (Thông hiểu).** Cho $\triangle ABC$ có ba cạnh $a = 5, b = 6, c = 7$. Tính diện tích tam giác bằng công thức Heron.

<details>
<summary>Đáp án</summary>

Nửa chu vi: $p = \dfrac{5 + 6 + 7}{2} = 9$.
$S = \sqrt{9(9 - 5)(9 - 6)(9 - 7)} = \sqrt{9 \cdot 4 \cdot 3 \cdot 2} = 6\sqrt{6}$.

</details>

**Bài tập 3 (Vận dụng).** Cho $\triangle ABC$ có $a = 7, b = 8, c = 13$. Tính số đo góc $\widehat{C}$.

<details>
<summary>Đáp án</summary>

$\cos C = \dfrac{a^2 + b^2 - c^2}{2ab} = \dfrac{49 + 64 - 169}{2 \cdot 7 \cdot 8} = \dfrac{-56}{112} = -\dfrac{1}{2} \implies \widehat{C} = 120^\circ$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Biết $2$ cạnh + góc xen giữa, hoặc biết $3$ cạnh $\implies$ dùng **định lí Cosin** ($a^2 = b^2 + c^2 - 2bc\cos A$).
- Biết $1$ cạnh + góc đối + một yếu tố nữa (hoặc tính $R$) $\implies$ dùng **định lí Sin** ($\dfrac{a}{\sin A} = \dfrac{b}{\sin B} = \dfrac{c}{\sin C} = 2R$).
- Chọn linh hoạt $5$ công thức diện tích: $S = \dfrac{1}{2}ab\sin C$, Heron $\sqrt{p(p-a)(p-b)(p-c)}$, $\dfrac{abc}{4R}$, và $pr$.
</div>
