---
layout: post
title: "Phương trình mặt cầu"
chapter: '55'
order: 4
lang: vi
categories:
- chapter55
lesson_type: required
excerpt: "Phương trình chính tắc và khai triển của mặt cầu tâm I(a; b; c) bán kính R trong Oxyz, cùng ứng dụng định vị vùng phủ sóng."
---

Một trạm phát sóng Wi-Fi hoặc một vệ tinh GPS phủ sóng đều ra mọi hướng trong không gian tạo thành một **mặt cầu** tâm $I(a; b; c)$ bán kính $R$. Tương tự phương trình đường tròn trong mặt phẳng $Oxy$, ta chỉ cần thêm bình phương tọa độ thứ ba $(z - c)^2$ để có ngay **phương trình mặt cầu** trong không gian $Oxyz$.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- viết **phương trình mặt cầu** dạng chính tắc $(x - a)^2 + (y - b)^2 + (z - c)^2 = R^2$ khi biết tâm và bán kính (hoặc đường kính);
- nhận diện phương trình mặt cầu dạng khai triển $x^2 + y^2 + z^2 - 2ax - 2by - 2cz + d = 0$ và tìm tâm, bán kính bằng điều kiện $a^2 + b^2 + c^2 - d > 0$;
- xét **vị trí tương đối giữa mặt phẳng và mặt cầu** (tiếp xúc khi $d = R$, cắt nhau theo đường tròn bán kính $r = \sqrt{R^2 - d^2}$);
- ứng dụng phương trình mặt cầu vào bài toán định vị GPS và vùng phủ sóng vô tuyến.

</div>

## Bài toán mở đầu

Hệ thống định vị toàn cầu (GPS) xác định vị trí điện thoại của bạn trong không gian bằng cách đo khoảng cách từ điện thoại đến các vệ tinh bay trên quỹ đạo. Nếu vệ tinh thứ nhất đang ở tọa độ $I_1(a_1; b_1; c_1)$ và gửi tín hiệu cho biết bạn cách nó đúng $R_1 = 20\,200\text{ km}$, thì vị trí của bạn phải nằm trên một **mặt cầu** tâm $I_1$, bán kính $R_1$. Khi giao thêm mặt cầu của vệ tinh thứ hai và thứ ba, máy thu GPS thu hẹp được vị trí chính xác của bạn tới từng mét!

Để máy tính giải được bài toán giao của các mặt cầu đó, ta cần biểu diễn tập hợp các điểm cách đều một tâm $I(a; b; c)$ một khoảng $R$ bằng một phương trình đại số.

**Câu hỏi:** Phương trình mặt cầu tâm $I(a; b; c)$ bán kính $R$ được suy ra từ công thức khoảng cách nào, và khi mặt phẳng cắt mặt cầu thì bán kính đường tròn giao tuyến phụ thuộc vào khoảng cách $d(I, (P))$ như thế nào?

## Trực giác và Khám phá

Mọi tính chất của mặt cầu đều bắt nguồn từ định nghĩa rất tự nhiên: **Mặt cầu $(S)$ tâm $I(a; b; c)$ bán kính $R$ là tập hợp tất cả các điểm $M(x; y; z)$ cách $I$ một khoảng đúng bằng $R$.**
- Bình phương hai vế của $IM = R$, ta có ngay $(x - a)^2 + (y - b)^2 + (z - c)^2 = R^2$.
- Khi khai triển hết các bình phương và chuyển $R^2$ sang vế trái, ta thu được dạng $x^2 + y^2 + z^2 - 2ax - 2by - 2cz + d = 0$ (trong đó $d = a^2 + b^2 + c^2 - R^2$). Ngược lại, muốn một phương trình dạng này thực sự là mặt cầu, đại lượng $R^2 = a^2 + b^2 + c^2 - d$ bắt buộc phải **dương ngặt**!
- **Khi một mặt phẳng $(P)$ đi ngang qua mặt cầu $(S)$:** Hãy hình dung dùng dao cắt một quả cam. Gọi $d = d(I, (P))$ là khoảng cách từ tâm $I$ đến mặt cắt $(P)$:
  - Nếu $d > R$: mặt phẳng nằm ngoài quả cam (không cắt).
  - Nếu $d = R$: mặt phẳng chạm nhẹ tại $1$ điểm (**tiếp xúc** với mặt cầu tại tiếp điểm là hình chiếu vuông góc của $I$ lên $(P)$).
  - Nếu $d < R$: mặt phẳng cắt mặt cầu theo một **đường tròn giao tuyến** có tâm là hình chiếu $H$ của $I$ lên $(P)$ và bán kính $r = \sqrt{R^2 - d^2}$ (theo định lí Pythagore!).

Hãy xoay hệ trục tọa độ $Oxyz$ trong mô hình 3D dưới đây để quan sát mặt cầu tâm $I(1; 1; 1)$ bán kính $R = 1{,}2$ bị cắt bởi mặt phẳng ngang $z = 0{,}8$ tạo thành đường tròn giao tuyến:

{% include interactive-frame.html path="interactives/chapter55/coordinate-3d.html" title="Minh hoạ: Hệ trục Oxyz và mặt cầu 3D" description="Xoay hệ trục Oxyz để quan sát mặt cầu và đường tròn giao tuyến với mặt phẳng." height="450px" %}

<div class="reel-video-card" style="max-width:420px;margin:1.25rem auto;">
  <video controls playsinline preload="metadata" style="width:100%;border-radius:14px;background:#060914;box-shadow:0 10px 30px rgba(0,0,0,0.35);">
    <source src="{{ site.baseurl }}/public/videos/reels/mj-5504-sphere-equation.mp4" type="video/mp4">
    <track kind="subtitles" srclang="vi" label="Tiếng Việt" src="{{ site.baseurl }}/public/videos/reels/mj-5504-sphere-equation.vtt">
  </video>
</div>

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Phương trình mặt cầu).**
1. **Dạng chính tắc:** Mặt cầu $(S)$ tâm $I(a; b; c)$, bán kính $R > 0$ có phương trình:
   $$(x - a)^2 + (y - b)^2 + (z - c)^2 = R^2.$$
2. **Dạng khai triển:** Phương trình $x^2 + y^2 + z^2 - 2ax - 2by - 2cz + d = 0$ là phương trình của một mặt cầu khi và chỉ khi **$a^2 + b^2 + c^2 - d > 0$**. Khi đó mặt cầu có tâm $I(a; b; c)$ và bán kính:
   $$R = \sqrt{a^2 + b^2 + c^2 - d}.$$
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter55/55_04_mat_cau.svg' | relative_url }}" alt="Mặt cầu tâm I bán kính R" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-statement" markdown="1">
**Vị trí tương đối giữa mặt phẳng $(P)$ và mặt cầu $(S)(I; R)$.** Gọi $d = d(I, (P))$:
- $d > R \iff (P)$ và $(S)$ không có điểm chung.
- $d = R \iff (P)$ **tiếp xúc** với $(S)$ tại duy nhất một điểm $H$ (với $H$ là hình chiếu của $I$ lên $(P)$).
- $d < R \iff (P)$ **cắt** $(S)$ theo giao tuyến là một đường tròn tâm $H$ và bán kính $r = \sqrt{R^2 - d^2}$ (khi $d = 0$, ta được đường tròn lớn nhất bán kính $R$).
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

- **Quên chia hệ số của $x^2, y^2, z^2$ trước khi tìm tâm:** Để đọc tâm $I(a; b; c)$ từ phương trình khai triển, hệ số trước $x^2, y^2, z^2$ bắt buộc phải bằng **$1$**. Nếu đề cho $2x^2 + 2y^2 + 2z^2 - 4x + 8y - 12z - 4 = 0$, phải chia cả hai vế cho $2$ trước rồi mới chia hệ số $x, y, z$ cho $-2$!
- **Nhầm dấu trừ thành cộng trong công thức $R$:** $R = \sqrt{a^2 + b^2 + c^2 - d}$ (trừ $d$, không phải cộng $d$). Nếu $d = -2$ thì $-d = +2$.
- **Quên kiểm tra điều kiện $a^2 + b^2 + c^2 - d > 0$:** Nếu $a^2 + b^2 + c^2 - d \le 0$ thì phương trình đã cho **không phải** là phương trình mặt cầu.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tìm tâm và bán kính từ phương trình khai triển).** Tìm tâm và bán kính mặt cầu $(S): x^2 + y^2 + z^2 - 2x + 4y - 6z - 2 = 0$.

**Lời giải.**
Chia các hệ số của $x, y, z$ cho $-2$, ta được: $a = 1$, $b = -2$, $c = 3$, và $d = -2$.
Kiểm tra điều kiện: $a^2 + b^2 + c^2 - d = 1^2 + (-2)^2 + 3^2 - (-2) = 1 + 4 + 9 + 2 = 16 > 0$.
Vậy $(S)$ là mặt cầu có tâm $I(1; -2; 3)$ và bán kính $R = \sqrt{16} = 4$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Viết phương trình mặt phẳng tiếp xúc với mặt cầu).** Cho mặt cầu $(S)$ có tâm $I(1; -2; 1)$ và điểm $M(2; 0; 3)$ nằm trên $(S)$. Viết phương trình mặt phẳng $(P)$ tiếp xúc với $(S)$ tại $M$.

**Lời giải.**
- Vì $(P)$ tiếp xúc với $(S)$ tại $M$ nên $(P)$ đi qua $M(2; 0; 3)$ và vuông góc với bán kính $IM$, tức là nhận $\vec{n} = \overrightarrow{IM}$ làm VTPT:
  $$\overrightarrow{IM} = (2 - 1;\; 0 - (-2);\; 3 - 1) = (1; 2; 2).$$
- Phương trình mặt phẳng $(P)$ là:
  $$1(x - 2) + 2(y - 0) + 2(z - 3) = 0 \iff x + 2y + 2z - 8 = 0.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Mặt phẳng cắt mặt cầu theo một đường tròn).** Cho mặt cầu $(S): x^2 + y^2 + z^2 - 4x + 2y - 4z - 16 = 0$ và mặt phẳng $(P): 2x - y + 2z + 3 = 0$. Chứng minh $(P)$ cắt $(S)$ theo một đường tròn và tính bán kính $r$ của đường tròn đó.

**Lời giải.**
- Mặt cầu $(S)$ có tâm $I(2; -1; 2)$ và bán kính:
  $$R = \sqrt{2^2 + (-1)^2 + 2^2 - (-16)} = \sqrt{4 + 1 + 4 + 16} = \sqrt{25} = 5.$$
- Khoảng cách từ tâm $I(2; -1; 2)$ đến $(P)$:
  $$d = d(I, (P)) = \dfrac{\lvert 2(2) - (-1) + 2(2) + 3 \rvert}{\sqrt{2^2 + (-1)^2 + 2^2}} = \dfrac{\lvert 4 + 1 + 4 + 3 \rvert}{3} = \dfrac{12}{3} = 4.$$
- Vì $d = 4 < R = 5$, mặt phẳng $(P)$ cắt mặt cầu $(S)$ theo một đường tròn có bán kính:
  $$r = \sqrt{R^2 - d^2} = \sqrt{5^2 - 4^2} = 3.$$
</div>

## Ứng dụng

1. **Vùng phủ sóng 5G và trạm phát Wi-Fi:** Một bộ phát sóng đặt trên trần nhà ở tọa độ $I(a; b; c)$ có tầm phủ sóng tối đa $R$ tạo thành một hình cầu trong không gian. Điểm sử dụng $M(x_M; y_M; z_M)$ nhận được sóng khi $(x_M - a)^2 + (y_M - b)^2 + (z_M - c)^2 \le R^2$; và vùng phủ sóng trên mặt sàn nằm ngang $z = 0$ chính là một **hình tròn giao tuyến** bán kính $r = \sqrt{R^2 - c^2}$!
2. **Xử lí va chạm vật thể (Bounding Sphere) trong Game 3D:** Để kiểm tra nhanh xem hai nhân vật hoặc hai hành tinh có va chạm nhau không trong game 3D, lập trình viên bọc mỗi vật thể bằng một mặt cầu tâm $I_1, I_2$ bán kính $R_1, R_2$ và chỉ cần kiểm tra điều kiện đơn giản $I_1 I_2 \le R_1 + R_2$.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa mặt cầu tâm I đi qua A và hai dạng phương trình mặt cầu]({{ site.baseurl }}/public/images/chapter55/ex_55_04_sphere_center_r.svg)

1. Tìm tâm và bán kính của mặt cầu $(S): x^2 + y^2 + z^2 + 6x - 2y - 4z - 11 = 0$.

<details markdown="1">
<summary>Đáp án</summary>

$a = -3, b = 1, c = 2, d = -11$.
Tâm $I(-3; 1; 2)$; bán kính $R = \sqrt{(-3)^2 + 1^2 + 2^2 - (-11)} = \sqrt{9 + 1 + 4 + 11} = \sqrt{25} = 5$.

</details>

2. Viết phương trình mặt cầu $(S)$ có tâm $I(1; -2; 3)$ và đi qua điểm $A(3; 0; 2)$.

<details markdown="1">
<summary>Đáp án</summary>

Bán kính $R = IA = \sqrt{(3 - 1)^2 + (0 + 2)^2 + (2 - 3)^2} = \sqrt{4 + 4 + 1} = 3$.
Phương trình mặt cầu: $(x - 1)^2 + (y + 2)^2 + (z - 3)^2 = 9$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa điều kiện tồn tại mặt cầu a² + b² + c² - d > 0]({{ site.baseurl }}/public/images/chapter55/ex_55_04_sphere_cond.svg)

3. Trong các phương trình sau, phương trình nào là phương trình của một mặt cầu? Nếu là mặt cầu, hãy tìm tâm và bán kính:
   a) $x^2 + y^2 + z^2 - 2x + 4y + 2z + 10 = 0$
   b) $2x^2 + 2y^2 + 2z^2 - 4x + 8y - 12z - 4 = 0$

<details markdown="1">
<summary>Đáp án</summary>

- a) $a = 1, b = -2, c = -1, d = 10 \implies a^2 + b^2 + c^2 - d = 1 + 4 + 1 - 10 = -4 < 0$. **Không phải** phương trình mặt cầu!
- b) Chia hai vế cho $2$: $x^2 + y^2 + z^2 - 2x + 4y - 6z - 2 = 0$. Lúc này $a = 1, b = -2, c = 3, d = -2 \implies R = \sqrt{1 + 4 + 9 + 2} = 4 > 0$. **Là mặt cầu** tâm $I(1; -2; 3)$, bán kính $R = 4$.

</details>

4. Cho mặt cầu $(S): (x - 1)^2 + (y + 2)^2 + (z - 3)^2 = 16$. Mặt cầu này có tiếp xúc với mặt phẳng $(Oxy)$ hay cắt $(Oxy)$ theo một đường tròn? Tính bán kính đường tròn giao tuyến (nếu có).

<details markdown="1">
<summary>Đáp án</summary>

Tâm $I(1; -2; 3)$, bán kính $R = 4$. Khoảng cách từ $I$ đến $(Oxy): z = 0$ là $d = \lvert 3 \rvert = 3 < R = 4$.
Vậy $(Oxy)$ **cắt** $(S)$ theo đường tròn bán kính $r = \sqrt{4^2 - 3^2} = \sqrt{7}$.

</details>

### Bậc 3: Phân tích và Chứng minh

5. Viết phương trình mặt cầu $(S)$ có tâm $I(2; 1; -1)$ và tiếp xúc với mặt phẳng $(P): 2x - 2y + z + 3 = 0$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $(S)$ tiếp xúc với $(P)$ nên bán kính bằng khoảng cách từ $I$ đến $(P)$:
$$R = d(I, (P)) = \dfrac{\lvert 2(2) - 2(1) + (-1) + 3 \rvert}{\sqrt{2^2 + (-2)^2 + 1^2}} = \dfrac{\lvert 4 - 2 - 1 + 3 \rvert}{3} = \dfrac{4}{3}.$$
Phương trình mặt cầu $(S)$: $(x - 2)^2 + (y - 1)^2 + (z + 1)^2 = \dfrac{16}{9}$.

</details>

6. Trong Ví dụ 3 (mặt cầu $(S)$ tâm $I(2; -1; 2)$ cắt mặt phẳng $(P): 2x - y + 2z + 3 = 0$ theo đường tròn $(C)$), hãy tìm tọa độ tâm $H$ của đường tròn giao tuyến $(C)$.

<details markdown="1">
<summary>Đáp án</summary>

Tâm $H$ của đường tròn giao tuyến là **hình chiếu vuông góc** của $I(2; -1; 2)$ lên $(P)$.
Đường thẳng $IH$ qua $I$ và nhận VTPT của $(P)$ làm VTCP $\vec{u} = (2; -1; 2)$:
$H(2 + 2t;\; -1 - t;\; 2 + 2t)$. Thay vào $(P)$:
$$2(2 + 2t) - (-1 - t) + 2(2 + 2t) + 3 = 0 \iff 9t + 12 = 0 \iff t = -\dfrac{4}{3}.$$
Vậy tâm đường tròn giao tuyến là $H\left(-\dfrac{2}{3};\; \dfrac{1}{3};\; -\dfrac{2}{3}\right)$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

7. Một học sinh kết luận rằng phương trình $x^2 + y^2 + z^2 - 2x + 2y + 4z + 6 = 0$ là phương trình mặt cầu tâm $I(1; -1; -2)$ bán kính $R = 0$. Kết luận này có hợp lí về mặt hình học không? Tập hợp điểm thỏa mãn phương trình đó thực chất là gì?

<details markdown="1">
<summary>Đáp án</summary>

Biến đổi thành tổng bình phương: $(x - 1)^2 + (y + 1)^2 + (z + 2)^2 = 0$.
Phương trình này chỉ có **duy nhất một nghiệm** là điểm $I(1; -1; -2)$, không phải một mặt cầu thực sự (vì định nghĩa mặt cầu yêu cầu bán kính $R > 0$). Đôi khi người ta gọi vui đó là "mặt cầu suy biến thành một điểm", nhưng về chuẩn mực thi cử phải kết luận **không phải** phương trình mặt cầu.

</details>

8. Khi viết phương trình mặt cầu đi qua $4$ điểm không đồng phẳng $A, B, C, D$, ta có thể giải hệ $4$ phương trình $4$ ẩn $(a, b, c, d)$ từ dạng khai triển, hoặc tìm giao điểm của $3$ mặt phẳng trung trực các đoạn $AB, AC, AD$. Theo bạn, cách nào tính toán bằng tay nhanh hơn trong bài thi trắc nghiệm?

<details markdown="1">
<summary>Đáp án</summary>

**Giải hệ $4$ phương trình $4$ ẩn $(a, b, c, d)$ từ dạng khai triển** thường nhanh và ít sai sót hơn! Vì khi thay tọa độ $4$ điểm vào $x^2 + y^2 + z^2 - 2ax - 2by - 2cz + d = 0$, ta thu được ngay một **hệ phương trình bậc nhất $4$ ẩn** (đặc biệt nếu một trong $4$ điểm là gốc $O(0; 0; 0)$ hoặc nằm trên các trục tọa độ thì các ẩn tự triệt tiêu rất nhanh).

</details>

### Bậc 5: Khám phá mở rộng

9. Trên mặt đất (xem gần đúng là một mặt cầu bán kính $R \approx 6\,371\text{ km}$), đường xích đạo và các đường vĩ tuyến thực chất là giao tuyến của Trái Đất với các mặt phẳng nằm ngang song song với mặt phẳng xích đạo! Nếu vĩ tuyến $60^\circ$ Bắc nằm ở mặt phẳng tạo góc $60^\circ$ so với tâm (khoảng cách từ tâm Trái Đất tới mặt phẳng vĩ tuyến $60^\circ$ là $d = R \sin 60^\circ$), hãy tính thử bán kính đường tròn vĩ tuyến $60^\circ$ Bắc!

10. Trong bài toán định vị GPS ở phần mở đầu, tại sao cần tới **3 hoặc 4 vệ tinh** (tức $3$ hoặc $4$ mặt cầu) để xác định chính xác một vị trí trên Trái Đất? Giao của $2$ mặt cầu là hình gì, giao của $3$ mặt cầu thường có bao nhiêu điểm?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Viết phương trình mặt cầu tâm $I(2; -1; 3)$ và bán kính $R = 5$.

<details markdown="1">
<summary>Đáp án</summary>

$(x - 2)^2 + (y + 1)^2 + (z - 3)^2 = 25$.

</details>

**Bài tập 2 (Thông hiểu).** Viết phương trình mặt cầu có đường kính $AB$ với $A(1; 3; -2)$ và $B(3; -1; 4)$.

<details markdown="1">
<summary>Đáp án</summary>

Tâm là trung điểm $I(2; 1; 1)$.
Bán kính $R = IA = \sqrt{(1-2)^2 + (3-1)^2 + (-2-1)^2} = \sqrt{1 + 4 + 9} = \sqrt{14}$.
Phương trình: $(x - 2)^2 + (y - 1)^2 + (z - 1)^2 = 14$.

</details>

**Bài tập 3 (Vận dụng).** Một trạm thu phát sóng 5G đặt tại vị trí $I(3; -4; 2)$ (đơn vị km) có bán kính phủ sóng $5\text{ km}$. Một người dùng đứng ở vị trí $M(6; -1; 3)$ có nằm trong vùng phủ sóng của trạm đó không?

<details markdown="1">
<summary>Đáp án</summary>

Khoảng cách từ $I$ đến $M$: $IM = \sqrt{(6-3)^2 + (-1+4)^2 + (3-2)^2} = \sqrt{9 + 9 + 1} = \sqrt{19} \approx 4{,}36\text{ km} < 5\text{ km}$.
Vậy người dùng **nằm trong** vùng phủ sóng!

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Phương trình mặt cầu tâm $I(a; b; c)$ bán kính $R > 0$: $(x - a)^2 + (y - b)^2 + (z - c)^2 = R^2$.
- Dạng khai triển $x^2 + y^2 + z^2 - 2ax - 2by - 2cz + d = 0$ là mặt cầu khi $a^2 + b^2 + c^2 - d > 0$, với bán kính $R = \sqrt{a^2 + b^2 + c^2 - d}$.
- Khi mặt phẳng $(P)$ cắt mặt cầu $(S)$ tại khoảng cách $d = d(I, (P)) < R$, bán kính đường tròn giao tuyến là $r = \sqrt{R^2 - d^2}$; khi $d = R$, mặt phẳng tiếp xúc mặt cầu.

</div>
