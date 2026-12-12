---
layout: thtt_article
title: "Từ một bài toán trong sách Bài tập Toán 10"
slug: "tu-mot-bai-toan-trong-sach-bai-tap-toan-10"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Công Chuẩn (GV THPT chuyên, Đại học Vinh, Nghệ An)"
issue: 566
month: 8
year: 2024
magazine_pages: "14–19"
pages: "14–19"
lang: vi
permalink: /thtt/566/tu-mot-bai-toan-trong-sach-bai-tap-toan-10/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Trong chương trình giáo dục phổ thông 2018 môn Toán lớp 10, kiến thức hình học được xây dựng theo mạch kiến thức: hình học tổng hợp, hình học vectơ và hình học tọa độ. Do đó trong dạy học giải bài tập toán giáo viên cần quan tâm bồi dưỡng cho học sinh năng lực nhìn nhận bài toán theo nhiều góc độ khác nhau, tạo cơ hội cho học sinh củng cố các phương pháp khác nhau để giải toán, góp phần bồi dưỡng cho học sinh năng lực tư duy biện chứng, nhìn nhận vấn đề trong mối quan hệ tương hỗ lẫn nhau, xác lập mối liên hệ giữa các chương mục khác nhau theo mạch kiến thức: tổng hợp, vectơ, tọa độ. Thấy được nét đẹp của toán học thông qua các biến hóa của các diễn đạt hình học. Đồng thời quan tâm khai thác kết quả bài toán ta sẽ thu được nhiều kết quả thú vị. Chúng ta bắt đầu bằng bài toán sau đây:

**Bài toán 1.** *(BT 4.15, SBT Toán 10, tập 1, tr.54, Bộ sách Kết nối tri thức với cuộc sống)*
*Cho tam giác $ABC$ có trực tâm $H$, trọng tâm $G$ và tâm đường tròn ngoại tiếp $O$.*
a) *Gọi $M$ là trung điểm của $BC$. Chứng minh rằng $AH = 2OM$.*
b) *Chứng minh rằng $\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} = \overrightarrow{OH}$.*
c) *Chứng minh rằng ba điểm $G, H, O$ cùng thuộc một đường thẳng (đường thẳng Euler).*

**Lời giải.** Đây là bài toán khá quen thuộc trong chương trình môn Toán lớp 10. Đọc đề bài toán ta có thể nhận ra ngay ý tưởng của các tác giả là sử dụng phương pháp vectơ để giải. Hai ý đầu là gợi ý để giải ý cuối. Tuy nhiên ta có thể giải bài toán này theo mạch kiến thức phương pháp tổng hợp, phương pháp vectơ và phương pháp tọa độ.

*Cách 1. Dùng phương pháp tổng hợp*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-04-1.svg' | relative_url }}" alt="Đường thẳng Euler bằng phương pháp tổng hợp">
</figure>

Để chứng minh ba điểm $G, H, O$ thẳng hàng ta quy về chứng minh $\widehat{OGM} = \widehat{HGA}$ ($M$ là trung điểm của $BC$). Theo giả thiết ta có $\dfrac{GM}{GA} = \dfrac{1}{2}$ và $\widehat{OMG} = \widehat{HAG}$ (so le trong). Bài toán quy về chứng minh $\triangle GAH \sim \triangle GMO$ hay $OM = \dfrac{1}{2}AH$.

Gọi $I$ là điểm đối xứng với $B$ qua $O$. Từ tính chất đường trung bình, ta có $OM = \dfrac{1}{2}CI$. Tứ giác $AHCI$ là hình bình hành nên $AH = CI = 2OM$. Từ đó ta suy ra điều phải chứng minh.

*Cách 2. Dùng phương pháp vectơ*
a) Theo trên ta thấy ngay $\overrightarrow{AH} = 2\overrightarrow{OM}$.
b) Ta có:
$$\overrightarrow{AH} = 2\overrightarrow{OM} \Leftrightarrow \overrightarrow{OH} - \overrightarrow{OA} = \overrightarrow{OB} + \overrightarrow{OC} \Leftrightarrow \overrightarrow{OH} = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC}.$$
c) Vì $G$ là trọng tâm tam giác $ABC$ nên $\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} = 3\overrightarrow{OG}$. Kết hợp với kết quả trên ta suy ra $\overrightarrow{OH} = 3\overrightarrow{OG}$. Từ đó ba điểm $G, H, O$ cùng thuộc một đường thẳng.

*Cách 3. Dùng phương pháp tọa độ*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-04-2.svg' | relative_url }}" alt="Đường thẳng Euler bằng phương pháp tọa độ">
</figure>

Gọi $K$ là chân đường cao hạ từ đỉnh $A$ của $\triangle ABC$. Chọn hệ trục tọa độ $Oxy$ sao cho $K \equiv O(0; 0)$, $B(b; 0)$, $C(c; 0)$, $A(0; a)$. Theo giả thiết $G$ là trọng tâm tam giác $ABC$ nên $G\left(\dfrac{b+c}{3}; \dfrac{a}{3}\right)$. Do $H \in AK$ nên $H(0; x)$. Tìm $x$ từ điều kiện:
$$\overrightarrow{BH} \cdot \overrightarrow{AC} = 0 \Leftrightarrow ax + bc = 0 \Leftrightarrow x = -\frac{bc}{a}.$$
Suy ra $H\left(0; -\dfrac{bc}{a}\right)$. Vì $M$ là trung điểm của $BC$ nên $M\left(\dfrac{b+c}{2}; 0\right)$. Theo giả thiết $OM \perp BC$ nên $O\left(\dfrac{b+c}{2}; y\right)$. Tìm $y$ từ điều kiện:
$$OB = OA \Leftrightarrow \left(\frac{b-c}{2}\right)^2 + y^2 = \left(\frac{b+c}{2}\right)^2 + (y - a)^2 \Leftrightarrow y = \frac{a^2 + bc}{2a} \Rightarrow O\left(\frac{b+c}{2}; \frac{a^2 + bc}{2a}\right).$$
a) Ta có $\overrightarrow{AH} = \left(0; -\dfrac{a^2 + bc}{a}\right)$, $\overrightarrow{OM} = \left(0; -\dfrac{a^2 + bc}{2a}\right)$, suy ra $\overrightarrow{AH} = 2\overrightarrow{OM}$.
b) Ta có $\overrightarrow{OH} = \left(-\dfrac{b+c}{2}; -\dfrac{a^2 + 3bc}{2a}\right)$;
$$\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} = \left(-\frac{b+c}{2}; \frac{bc - a^2}{2a}\right) + \left(\frac{b-c}{2}; -\frac{a^2 + bc}{2a}\right) + \left(\frac{c-b}{2}; -\frac{a^2 + bc}{2a}\right) = \left(-\frac{b+c}{2}; -\frac{a^2 + 3bc}{2a}\right).$$
Suy ra $\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} = \overrightarrow{OH}$.
c) Ta có $\overrightarrow{GO} = \left(\dfrac{b+c}{6}; \dfrac{a^2 + bc}{6a}\right)$, $\overrightarrow{GH} = \left(\dfrac{-b-c}{3}; \dfrac{-a^2 - bc}{3a}\right) \Rightarrow \overrightarrow{GH} = -2\overrightarrow{GO} \Rightarrow G, H, O$ cùng thuộc một đường thẳng.

---

Khai thác kết quả bài toán này ta thu được rất nhiều kết quả thú vị, chẳng hạn: áp dụng tính chất $OH^2 = \overrightarrow{OH}^2$ và $2\overrightarrow{OA}\cdot\overrightarrow{OB} = OA^2 + OB^2 - AB^2$ ta có:
$$OH^2 = \left(\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC}\right)^2 = 9R^2 - (AB^2 + BC^2 + CA^2).$$
Đặt $a = BC, b = CA, c = AB$ ta thu được bài toán:

**Bài toán 2.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O; R)$; $H$ là trực tâm tam giác $ABC$. Chứng minh rằng $OH^2 = 9R^2 - (a^2 + b^2 + c^2)$.*

Từ kết quả $OG = \dfrac{1}{3}OH$, $HG = \dfrac{2}{3}OH$ ta có ngay bài toán sau:

**Bài toán 3.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O; R)$ có trực tâm $H$, trọng tâm $G$. Chứng minh rằng:*
a) $OG^2 = R^2 - \dfrac{1}{9}(a^2 + b^2 + c^2)$;
b) $HG^2 = 4R^2 - \dfrac{4}{9}(a^2 + b^2 + c^2)$.

Để ý rằng $OH^2 \ge 0$, dấu bằng xảy ra khi $H \equiv O$ hay tam giác $ABC$ đều nên ta có bài toán:

**Bài toán 4.** *Chứng minh rằng trong mọi tam giác $ABC$ ta luôn có $a^2 + b^2 + c^2 \le 9R^2$.*

Lại có $a^2 + b^2 + c^2 \ge ab + bc + ca$, ta đi đến bài toán:

**Bài toán 5.** *Chứng minh rằng trong mọi tam giác $ABC$ ta luôn có $ab + bc + ca \le 9R^2$.*

Áp dụng bất đẳng thức Bunyakovsky, ta có $(a + b + c)^2 \le 3(a^2 + b^2 + c^2) \le 27R^2 \Rightarrow a + b + c \le 3\sqrt{3}R$. Ta đi đến bài toán:

**Bài toán 6.** *Chứng minh rằng trong mọi tam giác $ABC$ ta luôn có $a + b + c \le 3\sqrt{3}R$.*

Áp dụng bất đẳng thức Cauchy ta có $abc \le \left(\dfrac{a + b + c}{3}\right)^3 \le \left(\dfrac{3\sqrt{3}R}{3}\right)^3 = 3\sqrt{3}R^3$. Ta đi đến bài toán sau:

**Bài toán 7.** *Chứng minh rằng trong mọi tam giác $ABC$ ta luôn có $abc \le 3\sqrt{3}R^3$.*

Sử dụng các kết quả vừa thu được và áp dụng bất đẳng thức Cauchy ta có:

**Bài toán 8.** *Chứng minh rằng trong mọi tam giác $ABC$ ta luôn có:*
a) $\dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2} \ge \dfrac{1}{R^2}$;
b) $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \ge \dfrac{\sqrt{3} }{R}$;
c) $\dfrac{1}{p - a} + \dfrac{1}{p - b} + \dfrac{1}{p - c} \ge \dfrac{2\sqrt{3} }{R}$, với $p = \dfrac{a + b + c}{2}$.

Từ các kết quả trên kết hợp với định lí sin ta có ngay bài toán sau:

**Bài toán 9.** *Chứng minh rằng trong mọi tam giác $ABC$ ta luôn có:*
1) $\sin^2 A + \sin^2 B + \sin^2 C \le \dfrac{9}{4}$;
2) $\sin A \sin B + \sin B \sin C + \sin C \sin A \le \dfrac{9}{4}$;
3) $a\sin B + b\sin C + c\sin A \le \dfrac{9R}{2}$;
4) $\sin A + \sin B + \sin C \le \dfrac{3\sqrt{3} }{2}$;
5) $\sin A \sin B \sin C \le \dfrac{3\sqrt{3} }{8}$;
6) $\dfrac{1}{\sin^2 A} + \dfrac{1}{\sin^2 B} + \dfrac{1}{\sin^2 C} \ge 4$;
7) $\dfrac{1}{\sin A} + \dfrac{1}{\sin B} + \dfrac{1}{\sin C} \ge 2\sqrt{3}$.

Liên hệ với định lí côsin ta có ngay bài toán sau:

**Bài toán 10.** *Chứng minh rằng trong mọi tam giác $ABC$ ta luôn có:*
1) $bc\cos A + ca\cos B + ab\cos C \le \dfrac{9R^2}{2}$;
2) $\cot A + \cot B + \cot C \le \dfrac{9R^2}{4S}$.

Áp dụng công thức tính độ dài đường trung tuyến $m_a^2 + m_b^2 + m_c^2 = \dfrac{3}{4}(a^2 + b^2 + c^2)$ và áp dụng các bất đẳng thức Cauchy, Bunyakovsky ta giải được bài toán:

**Bài toán 11.** *Chứng minh rằng trong mọi tam giác $ABC$ ta luôn có:*
1) $m_a^2 + m_b^2 + m_c^2 \le \dfrac{27}{4}R^2$;
2) $m_a + m_b + m_c \le \dfrac{9}{2}R$;
3) $m_a\sin A + m_b\sin B + m_c\sin C \le \dfrac{9\sqrt{3}R}{4}$;
4) $m_a m_b m_c \le \dfrac{27R^3}{8}$;
5) $\dfrac{1}{m_a} + \dfrac{1}{m_b} + \dfrac{1}{m_c} \ge \dfrac{2}{R}$.

Liên hệ với công thức tính diện tích tam giác $S = pr = \dfrac{abc}{4R}$ ($r$ là bán kính đường tròn nội tiếp tam giác $ABC$) và $h_a + h_b + h_c = 2S\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) = \dfrac{ab + bc + ca}{2R}$, ta thu được bài toán:

**Bài toán 12.** *Chứng minh rằng trong mọi tam giác $ABC$ ta luôn có:*
a) $S \le \dfrac{3\sqrt{3} }{2}Rr$;
b) $S \le \dfrac{3\sqrt{3} }{4}R^2$;
c) $h_a + h_b + h_c \le \dfrac{9R}{2}$.

Áp dụng công thức $S = \sqrt{p(p-a)(p-b)(p-c)} = pr = (p-a)r_a = (p-b)r_b = (p-c)r_c$ với $r_a, r_b, r_c$ lần lượt là bán kính đường tròn bàng tiếp các góc $A, B, C$ và kết quả thu được ở trên ta giải được bài toán sau:

**Bài toán 13.** *Chứng minh rằng trong mọi tam giác $ABC$ ta luôn có $r_a + r_b + r_c \le \dfrac{9R^2}{4r}$.*

**Lời giải.** Ta có:
$$4r \cdot r_a = 4\frac{S}{p} \cdot \frac{S}{p - a} = 4\frac{p(p-a)(p-b)(p-c)}{p(p-a)} = (a + c - b)(a + b - c).$$
Áp dụng bất đẳng thức Cauchy ta thu được $4r \cdot r_a \le \left(\dfrac{a+c-b+a+b-c}{2}\right)^2 = a^2$. Lập luận tương tự ta có $4r \cdot r_b \le b^2$, $4r \cdot r_c \le c^2$. Suy ra $4r(r_a + r_b + r_c) \le a^2 + b^2 + c^2 \le 9R^2$ hay $r_a + r_b + r_c \le \dfrac{9R^2}{4r}$. Dấu bằng xảy ra khi tam giác $ABC$ đều.

---

Tiếp tục khai thác ta sẽ thu được nhiều kết quả thú vị nữa, bạn đọc làm tiếp nhé. Sử dụng kết quả bài toán 1 ta có thể giải được rất nhiều bài toán hay và khó. Đặc biệt là các bài toán trong hệ tọa độ $Oxy$, nếu giả thiết bài toán có liên quan đến trọng tâm $G$, trực tâm $H$ và tâm đường tròn ngoại tiếp $I$ của tam giác $ABC$. Khi biết tọa độ của hai trong ba điểm trên và sử dụng kết quả $\overrightarrow{IH} = 3\overrightarrow{IG}$ ta sẽ tìm được tọa độ điểm còn lại và đây chính là chìa khóa giúp ta giải được bài toán.

**Bài toán 14.** *Cho tam giác $ABC$ không cân, nội tiếp đường tròn tâm $O$ và có trực tâm $H$. Gọi $M, N, P$ lần lượt là trọng tâm các tam giác $OBC, OCA, OAB$ và $G'$ là trọng tâm của tam giác $MNP$. Chứng minh ba điểm $O, H, G'$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-04-3.svg' | relative_url }}" alt="Hình vẽ Bài toán 14">
</figure>

**Lời giải.** Do $M, N, P$ lần lượt là trọng tâm các tam giác $OBC, OCA, OAB$ nên ta có:
$$\overrightarrow{OM} = \frac{1}{3}(\overrightarrow{OB} + \overrightarrow{OC}), \quad \overrightarrow{ON} = \frac{1}{3}(\overrightarrow{OC} + \overrightarrow{OA}), \quad \overrightarrow{OP} = \frac{1}{3}(\overrightarrow{OA} + \overrightarrow{OB}).$$
Suy ra $\overrightarrow{OM} + \overrightarrow{ON} + \overrightarrow{OP} = \dfrac{2}{3}(\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC})$. Lại có $\overrightarrow{OM} + \overrightarrow{ON} + \overrightarrow{OP} = 3\overrightarrow{OG'}$ và $\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} = \overrightarrow{OH}$. Do đó $\overrightarrow{OG'} = \dfrac{2}{9}\overrightarrow{OH}$. Đến đây ta thu được điều phải chứng minh.

*Chú ý:* Gọi $G$ là trọng tâm tam giác $ABC$ ta có thể yêu cầu chứng minh ba điểm $O, G, G'$ thẳng hàng.

**Bài toán 15.** *Trong mặt phẳng với hệ trục tọa độ $Oxy$, cho tam giác $ABC$ có tọa độ tâm đường tròn ngoại tiếp, trọng tâm lần lượt là $I(4; 0), G\left(\dfrac{11}{3}; \dfrac{1}{3}\right)$. Tìm tọa độ các đỉnh $A, B, C$ của tam giác $ABC$, biết rằng đỉnh $B$ nằm trên đường thẳng $d: 2x + y - 1 = 0$ và điểm $M(4; 2)$ nằm trên đường cao kẻ từ đỉnh $B$ của tam giác $ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-04-4.svg' | relative_url }}" alt="Hình vẽ Bài toán 15">
</figure>

**Lời giải.** Gọi $H$ là trực tâm tam giác $ABC$, ta có $\overrightarrow{IH} = 3\overrightarrow{IG} \Rightarrow H(3; 1)$.

Phương trình đường cao $BH$ đi qua $H(3; 1), M(4; 2)$ nên có dạng $\dfrac{x-3}{4-3} = \dfrac{y-1}{2-1} \Leftrightarrow x - y - 2 = 0$.

Tọa độ đỉnh $B$ là nghiệm của hệ $\begin{cases} x - y - 2 = 0 \\ 2x + y - 1 = 0 \end{cases} \Leftrightarrow \begin{cases} x = 1 \\ y = -1 \end{cases} \Rightarrow B(1; -1)$.

Gọi $N$ là trung điểm của $AC$. Ta có $\overrightarrow{BN} = \dfrac{3}{2}\overrightarrow{BG} \Rightarrow N(5; 1)$.

Ta có $\vec{n}_{AC} = \vec{u}_{BH} = (1; 1)$. Phương trình $AC: 1(x - 5) + 1(y - 1) = 0 \Leftrightarrow x + y - 6 = 0$.

Do điểm $A$ thuộc đường thẳng $AC$ nên $A(t; 6 - t)$, kết hợp với $I(4; 0)$ là tâm đường tròn ngoại tiếp $\triangle ABC$ nên:
$$IA^2 = IB^2 \Leftrightarrow (t - 4)^2 + (6 - t)^2 = 10 \Leftrightarrow t = 3 \text{ hoặc } t = 7.$$
- Với $t = 3$ ta có $A(3; 3), C(7; -1)$.
- Với $t = 7$ ta có $A(7; -1), C(3; 3)$.

Vậy $A(3; 3), B(1; -1), C(7; -1)$ hoặc $A(7; -1), B(1; -1), C(3; 3)$.

**Bài toán 16.** *Trong mặt phẳng với hệ trục tọa độ $Oxy$, cho tam giác $ABC$ có phương trình đường thẳng chứa các đường cao kẻ từ các đỉnh $A, B, C$ lần lượt có phương trình là $x - 2y = 0$, $x - 2 = 0$, $x + y - 3 = 0$. Tìm tọa độ các đỉnh $A, B, C$ biết rằng bán kính đường tròn ngoại tiếp $\triangle ABC$ bằng $\sqrt{10}$ và đỉnh $A$ có hoành độ âm.*

**Lời giải.** Gọi $H, G, I$ lần lượt là trực tâm, trọng tâm, tâm đường tròn ngoại tiếp tam giác $ABC$. Từ giả thiết ta có ngay $H(2; 1)$.

Vì đỉnh $B$ thuộc đường thẳng $x - 2 = 0$ nên $B(2; m)$. Cạnh $AB$ đi qua $B(2; m)$ và vuông góc với đường cao kẻ từ $C$ nên có phương trình $1(x - 2) - 1(y - m) = 0 \Leftrightarrow x - y - 2 + m = 0$.

Tọa độ đỉnh $A$ là nghiệm của hệ $\begin{cases} x - y - 2 + m = 0 \\ x - 2y = 0 \end{cases} \Leftrightarrow \begin{cases} x = 4 - 2m \\ y = 2 - m \end{cases} \Rightarrow A(4 - 2m; 2 - m)$. Vì đỉnh $A$ có hoành độ âm nên $4 - 2m < 0 \Leftrightarrow m > 2$.

Cạnh $AC$ đi qua $A(4 - 2m; 2 - m)$ và vuông góc với đường cao kẻ từ đỉnh $B$ nên có phương trình $y - 2 + m = 0$.

Tọa độ đỉnh $C$ là nghiệm của hệ $\begin{cases} x + y - 3 = 0 \\ y - 2 + m = 0 \end{cases} \Leftrightarrow \begin{cases} x = 1 + m \\ y = 2 - m \end{cases} \Rightarrow C(1 + m; 2 - m)$.

Tọa độ trọng tâm $G$ của tam giác $ABC$ là $G\left(\dfrac{7 - m}{3}; \dfrac{4 - m}{3}\right)$. Ta có $\overrightarrow{GI} = -\dfrac{1}{2}\overrightarrow{GH} \Rightarrow I\left(\dfrac{5 - m}{2}; \dfrac{3 - m}{2}\right)$. Vì bán kính đường tròn ngoại tiếp $\triangle ABC$ bằng $\sqrt{10}$ nên:
$$IB = \sqrt{10} \Leftrightarrow \left(\frac{m - 1}{2}\right)^2 + \left(\frac{3m - 3}{2}\right)^2 = 10 \Leftrightarrow m = 3 \text{ hoặc } m = -1.$$
Đối chiếu điều kiện ta được $m = 3$. Suy ra tọa độ ba đỉnh của tam giác là $A(-2; -1), B(2; 3), C(4; -1)$.

**Bài toán 17.** *Trong mặt phẳng tọa độ $Oxy$, cho tam giác $ABC$ có trực tâm $H(3; 2)$ và tâm đường tròn ngoại tiếp tam giác $ABC$ là $I(2; 1)$. Phương trình đường thẳng chứa cạnh $AB: x - y + 1 = 0$. Xác định tọa độ các đỉnh của tam giác $ABC$ biết đỉnh $B$ có hoành độ lớn hơn hoành độ của đỉnh $A$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-04-5.svg' | relative_url }}" alt="Hình vẽ Bài toán 17">
</figure>

**Lời giải.** Ta có $\overrightarrow{IG} = \dfrac{1}{3}\overrightarrow{IH} \Rightarrow G\left(\dfrac{7}{3}; \dfrac{4}{3}\right)$.

Đường trung trực của đoạn thẳng $AB$ đi qua điểm $I(2; 1)$ và vuông góc với $AB$ nên có phương trình $1(x - 2) + 1(y - 1) = 0 \Leftrightarrow x + y - 3 = 0$.

Gọi $M$ là trung điểm của cạnh $AB$. Tọa độ điểm $M$ là nghiệm của hệ $\begin{cases} x + y - 3 = 0 \\ x - y + 1 = 0 \end{cases} \Leftrightarrow \begin{cases} x = 1 \\ y = 2 \end{cases} \Rightarrow M(1; 2)$.

Vì $G$ là trọng tâm của tam giác $ABC$ nên $\overrightarrow{GC} = 2\overrightarrow{MG} \Rightarrow C(5; 0)$. Ta có $IC = \sqrt{10}$.

Phương trình đường tròn ngoại tiếp tam giác $ABC$ là $(x - 2)^2 + (y - 1)^2 = 10$. Tọa độ các đỉnh $A$ và $B$ là nghiệm của hệ:
$$\begin{cases} (x - 2)^2 + (y - 1)^2 = 10 \\ x - y + 1 = 0 \end{cases} \Leftrightarrow \begin{cases} x = -1, y = 0 \\ \text{hoặc } x = 3, y = 4. \end{cases}$$
Do $x_A < x_B$ nên $A(-1; 0), B(3; 4)$.

---

Kết thúc bài viết chúng tôi xin đưa ra bài tập sau. Các bạn hãy giải bài toán này theo nhiều cách khác nhau và khai thác bài toán này để thu được những kết quả thú vị nhé!

**Bài toán.** *Cho hình vuông $ABCD$, $M$ là trung điểm của $BC$, $N$ là điểm nằm giữa $A$ và $C$. Đặt $x = \dfrac{AN}{AC}$. Tìm $x$ thỏa mãn $AM \perp BN$.*
