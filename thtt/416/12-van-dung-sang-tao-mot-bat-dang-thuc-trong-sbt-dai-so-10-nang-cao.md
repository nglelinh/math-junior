---
layout: thtt_article
title: "Vận dụng sáng tạo một bất đẳng thức trong sách Bài tập Đại số 10 Nâng cao"
slug: "12-van-dung-sang-tao-mot-bat-dang-thuc-trong-sbt-dai-so-10-nang-cao"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Văn Thiết (GV THPT Vinh Xuân, Phú Vang, Thừa Thiên - Huế)"
issue: 416
month: "02"
year: 2012
magazine_pages: "28–31"
pages: "28–31"
lang: vi
permalink: /thtt/416/12-van-dung-sang-tao-mot-bat-dang-thuc-trong-sbt-dai-so-10-nang-cao/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/416/photos/header-diendan.webp' | relative_url }}" alt="Diễn đàn dạy học toán">
</figure>

Trong sách Bài tập Đại số 10 Nâng cao, trang 117 có Bài tập 4.87 như sau:

*Chứng minh rằng nếu các số $a, b, c$ đều dương thì*

$$(a + b + c)(a^2 + b^2 + c^2) \ge 9abc. \tag{I}$$

*Đẳng thức xảy ra khi và chỉ khi $a = b = c$.*

Việc chứng minh BĐT (I) là dễ dàng, bằng cách áp dụng BĐT Cauchy cho ba số dương.

BĐT (I) tương đương với hai BĐT sau:

$$(a + b + c)\left(\frac{a}{bc} + \frac{b}{ca} + \frac{c}{ab}\right) \ge 9, \tag{II}$$

$$\left(\frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca}\right)(a^2 + b^2 + c^2) \ge 9. \tag{III}$$

Bây giờ chúng ta sẽ vận dụng các BĐT (I), (II), (III) để sáng tạo một số bài toán trong Lượng giác và Hình học.

## I. Vận dụng vào Lượng giác

**1)** Nếu tam giác $ABC$ nhọn thì vận dụng BĐT (I) cho ba số dương $\tan A, \tan B, \tan C$ ta có

$$(\tan A + \tan B + \tan C)(\tan^2 A + \tan^2 B + \tan^2 C) \ge 9\tan A \cdot \tan B \cdot \tan C.$$

Lại có $\tan A + \tan B + \tan C = \tan A \cdot \tan B \cdot \tan C$, suy ra

$$\tan^2 A + \tan^2 B + \tan^2 C \ge 9. \tag{1}$$

Đẳng thức xảy ra khi và chỉ khi $\tan A = \tan B = \tan C \Leftrightarrow A = B = C$. Vậy:

*Trong tam giác nhọn $ABC$ ta có BĐT $\tan^2 A + \tan^2 B + \tan^2 C \ge 9$. Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ là tam giác đều.*

**2)** Với tam giác $ABC$ bất kì. Áp dụng BĐT (I) với ba số dương $\cot\frac{A}{2}, \cot\frac{B}{2}, \cot\frac{C}{2}$ ta có

$$\left(\cot\frac{A}{2} + \cot\frac{B}{2} + \cot\frac{C}{2}\right)\left(\cot^2\frac{A}{2} + \cot^2\frac{B}{2} + \cot^2\frac{C}{2}\right) \ge 9\cot\frac{A}{2} \cdot \cot\frac{B}{2} \cdot \cot\frac{C}{2}.$$

Lại có $\cot\frac{A}{2} + \cot\frac{B}{2} + \cot\frac{C}{2} = \cot\frac{A}{2} \cdot \cot\frac{B}{2} \cdot \cot\frac{C}{2}$, suy ra

$$\cot^2\frac{A}{2} + \cot^2\frac{B}{2} + \cot^2\frac{C}{2} \ge 9.$$

Đẳng thức xảy ra khi và chỉ khi $\cot\frac{A}{2} = \cot\frac{B}{2} = \cot\frac{C}{2} \Leftrightarrow A = B = C$. Vậy:

*Trong tam giác $ABC$ ta có BĐT $\cot^2\frac{A}{2} + \cot^2\frac{B}{2} + \cot^2\frac{C}{2} \ge 9$. Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ là tam giác đều.*

**3)** Chúng ta đã biết các BĐT trong tam giác:

$$\sin\frac{A}{2} \cdot \sin\frac{B}{2} \cdot \sin\frac{C}{2} \le \frac{1}{8} \Leftrightarrow 18\sin\frac{A}{2} \cdot \sin\frac{B}{2} \cdot \sin\frac{C}{2} \le \frac{9}{4}$$

và $\sin^2 A + \sin^2 B + \sin^2 C \le \frac{9}{4}$.

Vậy thì, hãy so sánh hai biểu thức $18\sin\frac{A}{2} \cdot \sin\frac{B}{2} \cdot \sin\frac{C}{2}$ và $\sin^2 A + \sin^2 B + \sin^2 C$.

Vận dụng BĐT (I) với ba số dương $\sin A, \sin B, \sin C$ ta có

$$(\sin A + \sin B + \sin C)(\sin^2 A + \sin^2 B + \sin^2 C) \ge 9\sin A \cdot \sin B \cdot \sin C.$$

Lại có $\sin A + \sin B + \sin C = 4\cos\frac{A}{2} \cdot \cos\frac{B}{2} \cdot \cos\frac{C}{2}$ và áp dụng công thức góc nhân đôi suy ra

$$\sin^2 A + \sin^2 B + \sin^2 C \ge 18\sin\frac{A}{2} \cdot \sin\frac{B}{2} \cdot \sin\frac{C}{2}.$$

Vậy *trong tam giác $ABC$ ta có BĐT kép sau đây:*

$$18\sin\frac{A}{2} \cdot \sin\frac{B}{2} \cdot \sin\frac{C}{2} \le \sin^2 A + \sin^2 B + \sin^2 C \le \frac{9}{4}.$$

*Các đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ là tam giác đều.*

**4)** Từ BĐT $\tan^2 A + \tan^2 B + \tan^2 C \ge 9$ và $\tan^2 A + \tan^2 B + \tan^2 C \ge \tan A \cdot \tan B + \tan B \cdot \tan C + \tan C \cdot \tan A$, hỏi có tồn tại BĐT mạnh hơn: $\tan A \cdot \tan B + \tan B \cdot \tan C + \tan C \cdot \tan A \ge 9$?

Câu trả lời là **có**. Thật vậy, trong tam giác nhọn $ABC$, áp dụng BĐT (II) với ba số dương $\cos A, \cos B, \cos C$ ta có

$$(\cos A + \cos B + \cos C)\left(\frac{\cos A}{\cos B \cdot \cos C} + \frac{\cos B}{\cos C \cdot \cos A} + \frac{\cos C}{\cos A \cdot \cos B}\right) \ge 9. \tag{*}$$

Mặt khác, ta có

$$\frac{\cos A}{\cos B \cdot \cos C} = \frac{-\cos(B + C)}{\cos B \cdot \cos C} = \frac{\sin B \cdot \sin C - \cos B \cdot \cos C}{\cos B \cdot \cos C} = \tan B \cdot \tan C - 1.$$

Tương tự $\frac{\cos B}{\cos C \cdot \cos A} = \tan C \cdot \tan A - 1$, $\frac{\cos C}{\cos A \cdot \cos B} = \tan A \cdot \tan B - 1$.

Kết hợp với BĐT $(*)$ suy ra

$$\tan A \cdot \tan B + \tan B \cdot \tan C + \tan C \cdot \tan A \ge \frac{9}{\cos A + \cos B + \cos C} + 3. \tag{**}$$

Lại có $\cos A + \cos B + \cos C \le \frac{3}{2}$ nên

$$\frac{9}{\cos A + \cos B + \cos C} + 3 \ge 6 + 3 = 9. \tag{***}$$

Từ $(**)$ và $(***)$ suy ra BĐT $\tan A \cdot \tan B + \tan B \cdot \tan C + \tan C \cdot \tan A \ge 9$.

Đẳng thức xảy ra khi và chỉ khi $\cos A = \cos B = \cos C \Leftrightarrow A = B = C$. Vậy:

*Trong tam giác nhọn $ABC$ ta có $\tan A \cdot \tan B + \tan B \cdot \tan C + \tan C \cdot \tan A \ge 9$. Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ là tam giác đều.*

**5)** Chúng ta đã biết các BĐT trong tam giác:

$$\sin A + \sin B + \sin C \le \frac{3\sqrt{3}}{2}; \qquad \cot A + \cot B + \cot C \ge \sqrt{3}.$$

Hãy so sánh tích số $\frac{3\sqrt{3}}{2} \cdot \sqrt{3} = \frac{9}{2}$ với tích $(\sin A + \sin B + \sin C)(\cot A + \cot B + \cot C)$.

Áp dụng BĐT (II) với ba số dương $\sin A, \sin B, \sin C$ ta có

$$(\sin A + \sin B + \sin C)\left(\frac{\sin A}{\sin B \cdot \sin C} + \frac{\sin B}{\sin C \cdot \sin A} + \frac{\sin C}{\sin A \cdot \sin B}\right) \ge 9.$$

Mặt khác, ta có

$$\frac{\sin A}{\sin B \cdot \sin C} = \frac{\sin(B + C)}{\sin B \cdot \sin C} = \frac{\sin B \cdot \cos C + \cos B \cdot \sin C}{\sin B \cdot \sin C} = \cot C + \cot B.$$

Tương tự $\frac{\sin B}{\sin C \cdot \sin A} = \cot A + \cot C$, $\frac{\sin C}{\sin A \cdot \sin B} = \cot B + \cot A$.

Suy ra $(\sin A + \sin B + \sin C)(\cot A + \cot B + \cot C) \ge \frac{9}{2}$.

Đẳng thức xảy ra khi và chỉ khi $\sin A = \sin B = \sin C \Leftrightarrow A = B = C$. Vậy:

*Trong tam giác $ABC$ ta có $(\sin A + \sin B + \sin C)(\cot A + \cot B + \cot C) \ge \frac{9}{2}$. Đẳng thức xảy ra khi và chỉ khi $ABC$ là tam giác đều.*

## II. Vận dụng vào Hình học

**Bài toán 1.** *Cho tứ diện $OABC$ vuông tại $O$. Gọi $\alpha, \beta, \gamma$ lần lượt là số đo các góc tạo bởi đường cao $OH$ với các cạnh $OA, OB, OC$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = \frac{1}{\sin\alpha \cdot \sin\beta} + \frac{1}{\sin\beta \cdot \sin\gamma} + \frac{1}{\sin\gamma \cdot \sin\alpha}.$$

**Lời giải.** Đặt $OA = a, OB = b, OC = c$. Chọn hệ trục tọa độ $Oxyz$ như hình 1. Khi đó $O(0; 0; 0)$, $A(a; 0; 0)$, $B(0; b; 0)$, $C(0; 0; c)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/416/figures/fig-12-h1.svg' | relative_url }}" alt="Hình 1 — Tứ diện vuông OABC trong hệ trục Oxyz">
  <figcaption>Hình 1</figcaption>
</figure>

Phương trình $\text{mp}(ABC)$ là

$$\frac{x}{a} + \frac{y}{b} + \frac{z}{c} = 1 \Leftrightarrow bcx + cay + abz - abc = 0.$$

Vì $OH \perp \text{mp}(ABC)$ nên đường thẳng $OH$ nhận $\vec{n} = (bc; ca; ab)$ làm VTCP. Rõ ràng $\vec{i} = (1; 0; 0)$ là VTCP của đường thẳng $OA$.

Do đó $\cos\alpha = \frac{|\vec{n} \cdot \vec{i}|}{|\vec{n}| \cdot |\vec{i}|} = \frac{bc}{\sqrt{a^2 b^2 + b^2 c^2 + c^2 a^2}}$.

Suy ra $\cos^2\alpha = \frac{b^2 c^2}{a^2 b^2 + b^2 c^2 + c^2 a^2}$; tương tự $\cos^2\beta = \frac{c^2 a^2}{a^2 b^2 + b^2 c^2 + c^2 a^2}$, $\cos^2\gamma = \frac{a^2 b^2}{a^2 b^2 + b^2 c^2 + c^2 a^2}$.

Từ đó ta có

$$\cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1 \Leftrightarrow \sin^2\alpha + \sin^2\beta + \sin^2\gamma = 2. \tag{1}$$

Áp dụng BĐT (III) với ba số dương $\sin\alpha, \sin\beta, \sin\gamma$ ta có

$$\left(\frac{1}{\sin\alpha \cdot \sin\beta} + \frac{1}{\sin\beta \cdot \sin\gamma} + \frac{1}{\sin\gamma \cdot \sin\alpha}\right)(\sin^2\alpha + \sin^2\beta + \sin^2\gamma) \ge 9. \tag{2}$$

Từ (1) và (2) suy ra

$$P = \frac{1}{\sin\alpha \cdot \sin\beta} + \frac{1}{\sin\beta \cdot \sin\gamma} + \frac{1}{\sin\gamma \cdot \sin\alpha} \ge \frac{9}{2}.$$

Đẳng thức xảy ra khi và chỉ khi $\sin\alpha = \sin\beta = \sin\gamma \Leftrightarrow \cos^2\alpha = \cos^2\beta = \cos^2\gamma \Leftrightarrow a = b = c$.

Vậy $\min P = \frac{9}{2} \Leftrightarrow OABC$ là tứ diện vuông cân ở $O$. $\blacksquare$

**Bài toán 2.** *Cho tứ diện $ABCD$ có $AB = CD$, $AC = BD$, $AD = BC$ và số đo các góc tạo bởi các mặt phẳng $(DBC)$, $(DCA)$, $(DAB)$ với mặt phẳng $(ABC)$ tương ứng là $\alpha, \beta, \gamma$ đều nhọn. Tìm giá trị nhỏ nhất của biểu thức*

$$T = \frac{\cos\alpha}{\cos\beta \cdot \cos\gamma} + \frac{\cos\beta}{\cos\gamma \cdot \cos\alpha} + \frac{\cos\gamma}{\cos\alpha \cdot \cos\beta}.$$

**Lời giải.** Ta có $\triangle ABC = \triangle DBC = \triangle DCA = \triangle DAB$ (c.c.c). Kí hiệu diện tích các tam giác này là $S$.

Gọi $H, K, N, M$ theo thứ tự là hình chiếu vuông góc của $D$ trên $\text{mp}(ABC)$, $BC, CA, AB$ như hình 2.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/416/figures/fig-12-h2.svg' | relative_url }}" alt="Hình 2 — Tứ diện ABCD">
  <figcaption>Hình 2</figcaption>
</figure>

Khi đó $\widehat{DKH} = \alpha$, $\widehat{DNH} = \beta$, $\widehat{DMH} = \gamma$.

Theo định lí hình chiếu ta có $S_{HBC} = S_{DBC} \cdot \cos\alpha = S \cdot \cos\alpha$. Tương tự $S_{HCA} = S \cdot \cos\beta$, $S_{HAB} = S \cdot \cos\gamma$.

Do các góc $\alpha, \beta, \gamma$ đều nhọn nên điểm $H$ nằm trong tam giác $ABC$, suy ra

$$S_{ABC} = S_{HBC} + S_{HCA} + S_{HAB} \Leftrightarrow S = S(\cos\alpha + \cos\beta + \cos\gamma) \Leftrightarrow \cos\alpha + \cos\beta + \cos\gamma = 1. \tag{3}$$

Áp dụng BĐT (II) với ba số dương $\cos\alpha, \cos\beta, \cos\gamma$ ta có

$$(\cos\alpha + \cos\beta + \cos\gamma)\left(\frac{\cos\alpha}{\cos\beta \cdot \cos\gamma} + \frac{\cos\beta}{\cos\gamma \cdot \cos\alpha} + \frac{\cos\gamma}{\cos\alpha \cdot \cos\beta}\right) \ge 9. \tag{4}$$

Từ (3) và (4) suy ra

$$T = \frac{\cos\alpha}{\cos\beta \cdot \cos\gamma} + \frac{\cos\beta}{\cos\gamma \cdot \cos\alpha} + \frac{\cos\gamma}{\cos\alpha \cdot \cos\beta} \ge 9.$$

Đẳng thức xảy ra khi và chỉ khi

$$\cos\alpha = \cos\beta = \cos\gamma \Leftrightarrow \begin{cases} HK = HN = HM \\ S_{HBC} = S_{HCA} = S_{HAB} \end{cases} \Leftrightarrow \begin{cases} H \text{ là tâm đường tròn nội tiếp tam giác } ABC \\ H \text{ là trọng tâm của tam giác } ABC \end{cases}$$

$\Leftrightarrow ABC$ là tam giác đều. Vậy $\min T = 9$ khi $ABCD$ là tứ diện đều. $\blacksquare$

**Bài toán 3.** *Cho tứ diện $OABC$ vuông ở $O$ có đường cao $OH = h$. Kí hiệu $S_1, S_2, S_3$ theo thứ tự là diện tích các tam giác $OAB, OBC, OCA$. Tìm giá trị nhỏ nhất của tổng $S = S_1 + S_2 + S_3$.*

**Lời giải.** Đặt $OA = a, OB = b, OC = c$. Chọn hệ trục tọa độ $Oxyz$ như hình 1. Độ dài đường cao $OH$ là

$$OH = h = d(O, (ABC)) = \frac{abc}{\sqrt{a^2 b^2 + b^2 c^2 + c^2 a^2}}.$$

Suy ra

$$h^2 = \frac{a^2 b^2 c^2}{a^2 b^2 + b^2 c^2 + c^2 a^2} \Leftrightarrow \frac{1}{h^2} = \frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}. \tag{5}$$

Áp dụng BĐT (III) với ba số dương $\frac{1}{a}, \frac{1}{b}, \frac{1}{c}$ ta có

$$(ab + bc + ca)\left(\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}\right) \ge 9. \tag{6}$$

Từ (5) và (6) suy ra $ab + bc + ca \ge 9h^2 \Leftrightarrow S_1 + S_2 + S_3 \ge \frac{9}{2}h^2$, suy ra $S \ge \frac{9}{2}h^2$.

Đẳng thức xảy ra khi và chỉ khi $\frac{1}{a} = \frac{1}{b} = \frac{1}{c} \Leftrightarrow a = b = c$.

Vậy $\min S = \frac{9}{2}h^2$, khi $OABC$ là tứ diện vuông cân ở $O$. $\blacksquare$

## Bài tập

**Bài 1.** Cho tứ diện $OABC$ vuông ở $O$. Kí hiệu $S, S_1, S_2, S_3$ theo thứ tự là diện tích các tam giác $ABC, OBC, OCA, OAB$. Chứng minh rằng

$$\frac{1}{S_1 S_2} + \frac{1}{S_2 S_3} + \frac{1}{S_3 S_1} \ge \frac{9}{S^2}.$$

**Bài 2.** Chứng minh rằng nếu $a, b, c$ là độ dài các cạnh của tam giác thì

$$a^2 + b^2 + c^2 \ge 18Rr,$$

trong đó $R, r$ theo thứ tự là bán kính đường tròn ngoại tiếp và nội tiếp tam giác đó.
