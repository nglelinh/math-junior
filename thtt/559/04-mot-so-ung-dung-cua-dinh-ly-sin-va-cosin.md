---
layout: thtt_article
title: "Một số ứng dụng của định lý sin và côsin"
slug: "04-mot-so-ung-dung-cua-dinh-ly-sin-va-cosin"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Công Chuẩn (GV THPT chuyên, Đại học Vinh)"
issue: 559
month: 1
year: 2024
magazine_pages: "14–20"
pages: "14–20"
lang: vi
permalink: /thtt/559/04-mot-so-ung-dung-cua-dinh-ly-sin-va-cosin/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Trong chương trình, Sách giáo khoa năm 2006 và trong chương trình GDPT năm 2018 nội dung định lý côsin và định lý sin chiếm một vị trí khá quan trọng trong chương trình GDPT môn Toán lớp 10. Việc khai thác ứng dụng của định lý côsin và định lý sin có thể giúp học sinh phát triển các năng lực trí tuệ như: quan sát, ghi nhớ, trí tưởng tượng, tư duy độc lập, linh hoạt, sáng tạo, vận dụng kiến thức đã học để giải quyết vấn đề đặt ra một cách tốt nhất không chỉ trong nội bộ toán học mà còn biết vận dụng kiến thức đã học để giải các bài toán đặt ra trong thực tiễn. Góp phần phát triển năng lực tư duy và lập luận toán học cho học sinh. Giúp các em ngày càng tiến bộ và cảm thấy vui khi nhận ra ý nghĩa học Toán rất có ích cho cuộc sống hằng ngày.

Nội dung của định lý côsin và định lý sin được phát biểu như sau:

**Định lý côsin.** Trong tam giác $ABC$ bất kì với $BC = a,\ CA = b,\ AB = c$ ta có:
$$a^2 = b^2 + c^2 - 2bc\cos A, \qquad b^2 = c^2 + a^2 - 2ca\cos B, \qquad c^2 = a^2 + b^2 - 2ab\cos C.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/figures/fig-04-1.svg' | relative_url }}" alt="Tam giác ABC với các cạnh a, b, c">
</figure>

*Hệ quả:*
$$\cos A = \frac{b^2 + c^2 - a^2}{2bc}; \qquad \cos B = \frac{c^2 + a^2 - b^2}{2ca}; \qquad \cos C = \frac{a^2 + b^2 - c^2}{2ab}.$$

**Định lý sin.** Trong tam giác $ABC$ bất kỳ với $BC = a,\ CA = b,\ AB = c$ và $R$ là bán kính đường tròn ngoại tiếp, ta có:
$$\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C} = 2R.$$

*Hệ quả:*
- $R = \dfrac{a}{2\sin A} = \dfrac{b}{2\sin B} = \dfrac{c}{2\sin C}$;
- $a = 2R\sin A,\ b = 2R\sin B,\ c = 2R\sin C$;
- $\sin A = \dfrac{a}{2R},\ \sin B = \dfrac{b}{2R},\ \sin C = \dfrac{c}{2R}$.

Sau đây là một số ứng dụng của định lý côsin và định lý sin trong hoạt động giải toán:

## 1. Tính các yếu tố cạnh, góc và bán kính đường tròn ngoại tiếp tam giác

**Bài 1.** *Cho tam giác $ABC$ có độ dài ba cạnh $a, b, c$ thỏa mãn $\dfrac{1}{a + b} + \dfrac{1}{b + c} = \dfrac{3}{a + b + c}$. Hãy tính số đo góc $\widehat{B}$.*

**Lời giải.** Từ giả thiết ta có:
$$\frac{a + b + c}{a + b} + \frac{a + b + c}{b + c} = 3 \Leftrightarrow 1 + \frac{c}{a + b} + 1 + \frac{a}{b + c} = 3 \Leftrightarrow \frac{c}{a + b} + \frac{a}{b + c} = 1$$
$$\Leftrightarrow bc + c^2 + a^2 + ab = ab + ac + b^2 + bc \Leftrightarrow c^2 + a^2 - b^2 = ca.$$
Áp dụng định lý côsin ta được: $\cos B = \dfrac{c^2 + a^2 - b^2}{2ca} = \dfrac{ca}{2ca} = \dfrac{1}{2} \Leftrightarrow \widehat{B} = 60^\circ$.

**Bài 2.** *Cho tam giác $ABC$ có độ dài ba cạnh $a = 4,\ b = 5,\ c = 8$. Hãy tính giá trị biểu thức $P = \sin A + 4\sin B - 3\sin C$.*

**Lời giải.** Áp dụng định lý sin ta có:
$$P = \frac{a}{2R} + \frac{4b}{2R} - \frac{3c}{2R} = \frac{a + 4b - 3c}{2R} = \frac{4 + 20 - 24}{2R} = 0.$$

**Bài 3** *(Đề thi chọn HSG Toán 10, Sở GD&ĐT Hà Tĩnh, năm học 2022 – 2023)*. *Cho tam giác $ABC$ không vuông có độ dài đường trung tuyến kẻ từ $A$ là $m_a = 5$, độ dài các đường cao kẻ từ $B$ và $C$ lần lượt là $h_b = 8$ và $h_c = 6$. Tính $\cos A$.*

**Lời giải.** Ta có:
$$\sin A = \frac{h_b}{c} = \frac{8}{c} \Rightarrow c = \frac{8}{\sin A}; \qquad \sin A = \frac{h_c}{b} = \frac{6}{b} \Rightarrow b = \frac{6}{\sin A};$$
$$25 = m_a^2 = \frac{b^2 + c^2}{2} - \frac{a^2}{4} \Leftrightarrow a^2 = 2(b^2 + c^2) - 100.$$
Áp dụng định lý côsin, ta có:
$$\cos A = \frac{b^2 + c^2 - a^2}{2bc} = \frac{100 - (b^2 + c^2)}{2bc} = \frac{100 - \left(\dfrac{36}{\sin^2 A} + \dfrac{64}{\sin^2 A}\right)}{2 \cdot \dfrac{6}{\sin A} \cdot \dfrac{8}{\sin A} } = -\frac{25}{24}\cos^2 A.$$
Suy ra $\cos A = -\dfrac{24}{25}$ (vì $\cos A \ne 0$ do $\triangle ABC$ không vuông).

**Bài 4** *(Đề thi chọn HSG Toán 10, Sở GD&ĐT Hải Dương, năm học 2022 – 2023)*. *Cho tam giác $ABC$ có độ dài ba cạnh là $BC = a,\ CA = b,\ AB = c$; góc $\widehat{A} = 60^\circ$ và $\dfrac{b - c}{a + c} = 2(\cos B - 1)$. Tính số đo các góc $B$ và $C$.*

**Lời giải.** $\widehat{A} = 60^\circ$ nên áp dụng định lý côsin ta có:
$$b^2 + c^2 - a^2 = bc \Leftrightarrow a^2 - b^2 = c^2 - bc \quad (1) \qquad \text{hay} \qquad c^2 - a^2 = bc - b^2 \quad (2).$$
Lại có:
$$\frac{b - c}{a + c} = 2(\cos B - 1) \Leftrightarrow \frac{b - c}{a + c} = \frac{a^2 + c^2 - b^2 - 2ac}{ac} \Leftrightarrow \frac{b - c}{a + c} = \frac{2c^2 - bc - 2ac}{ac} \Leftrightarrow \frac{b - c}{a + c} = \frac{2c - b - 2a}{a}$$
$$\Leftrightarrow (b - c)a = (a + c)(2c - b - 2a) \Leftrightarrow 2ab - ca = 2(c^2 - a^2) - cb \quad (3).$$
Từ $(2)$ và $(3)$ ta được: $2ab - ca = bc - 2b^2 \Leftrightarrow (a + b)(2b - c) = 0 \Leftrightarrow c = 2b$.
Thay vào $(1)$ được: $a^2 + b^2 = c^2$. Vậy tam giác $ABC$ vuông tại $C$ và khi đó $\widehat{B} = 30^\circ$.

## 2. Chứng minh các đẳng thức liên quan đến yếu tố cạnh, góc, bán kính đường tròn ngoại tiếp, bán kính đường tròn nội tiếp trong tam giác

**Bài 5.** *Chứng minh rằng trong mọi tam giác $ABC$ ta luôn có $a\cos B + b\cos A = c$.*

**Lời giải.** Áp dụng định lý côsin, ta có:
$$a\cos B + b\cos A = a \cdot \frac{a^2 + c^2 - b^2}{2ac} + b \cdot \frac{b^2 + c^2 - a^2}{2bc} = \frac{a^2 + c^2 - b^2 + b^2 + c^2 - a^2}{2c} = c.$$
*Chú ý.* Ngoài cách giải trên, áp dụng định lý sin ta có: $a\cos B + b\cos A = 2R(\sin A\cos B + \cos A\sin B) = 2R\sin(A + B) = 2R\sin C = c$.

**Bài 6 (Định lý Stewart).** *Cho tam giác $ABC$, $D$ là một điểm bất kỳ trên cạnh $BC$. Đặt $AD = d,\ BD = m,\ DC = n$. Chứng minh rằng $ad^2 = mb^2 + nc^2 - mna$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/figures/fig-04-2.svg' | relative_url }}" alt="Hình vẽ Bài 6: Định lý Stewart">
</figure>

Vẽ đường cao $AH$. Áp dụng định lý côsin đối với tam giác $ABD$ và $ACD$ ta có:
$$c^2 = d^2 + m^2 - 2dm\cos\widehat{ADB} = d^2 + m^2 - 2m \cdot HD \quad (4).$$
$$b^2 = d^2 + n^2 - 2dn\cos\widehat{ADC} = d^2 + n^2 + 2dn\cos\widehat{ADB} = d^2 + n^2 + 2n \cdot HD \quad (5).$$
Nhân cả hai vế của $(4)$ và $(5)$ lần lượt với $n$ và $m$ rồi cộng lại, ta có:
$$nc^2 + mb^2 = d^2(m + n) + mn(m + n) \quad (6).$$
Do $m + n = a$ nên từ $(6)$ ta thu được: $ad^2 = mb^2 + nc^2 - mna$.

*Chú ý.*
- Nếu $AD$ là đường trung tuyến, khi ấy $m = n = \dfrac{a}{2}$ ta có: $a \cdot m_a^2 = \dfrac{a}{2}(b^2 + c^2) - a \cdot \dfrac{a^2}{4} \Rightarrow m_a^2 = \dfrac{b^2 + c^2}{2} - \dfrac{a^2}{4}$ $(7)$. $(7)$ là công thức tính độ dài đường trung tuyến.
- Nếu $AD$ là đường phân giác trong, khi đó ta có: $\dfrac{m}{n} = \dfrac{c}{b} \Rightarrow m = \dfrac{ac}{b + c},\ n = \dfrac{ab}{b + c}$. Suy ra:
$$ad^2 = \frac{ac}{b + c}b^2 + \frac{ab}{b + c}c^2 - a \cdot \frac{a^2bc}{(b + c)^2} \Leftrightarrow d^2 = \frac{bc\bigl[b^2 + c^2 - a^2 + 2bc\bigr]}{(b + c)^2} \Rightarrow d = \frac{2bc\cos\dfrac{A}{2} }{b + c}.$$
Đây là công thức tính độ dài đường phân giác trong góc $A$.

**Bài 7.** *Chứng minh rằng trong mọi tam giác $ABC$ ta đều có $a\sin(B - C) + b\sin(C - A) + c\sin(A - B) = 0$ $(8)$.*

**Lời giải.** Áp dụng định lý sin cho $\triangle ABC$, ta có:
$$\begin{aligned}
\text{VT}(8) &= 2R\bigl[\sin A\sin(B - C) + \sin B\sin(C - A) + \sin C\sin(A - B)\bigr] \\
&= 2R\bigl[\sin(B + C)\sin(B - C) + \sin(C + A)\sin(C - A) + \sin(A + B)\sin(A - B)\bigr] \\
&= R(\cos 2C - \cos 2B + \cos 2A - \cos 2C + \cos 2B - \cos 2A) = 0 = \text{VP}(8)\ (\text{đpcm}).
\end{aligned}$$

**Bài 8.** *Cho tam giác $ABC$. Gọi $H$ là trực tâm tam giác; $R_1, R_2, R_3$ tương ứng là các bán kính đường tròn ngoại tiếp các tam giác $HBC, HCA, HAB$. Chứng minh rằng $R_1 = R_2 = R_3 = R$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/figures/fig-04-3.svg' | relative_url }}" alt="Hình vẽ Bài 8: Tam giác ABC và trực tâm H">
</figure>

Áp dụng định lý sin đối với tam giác $HBC$ ta có: $R_1 = \dfrac{BC}{2\sin\widehat{BHC}}$ $(9)$.
Do $\widehat{BHC} + \widehat{A} = 180^\circ$ nên từ $(9)$ suy ra: $R_1 = \dfrac{a}{2\sin A}$ $(10)$.
Áp dụng định lý sin đối với tam giác $ABC$ ta có: $R = \dfrac{a}{2\sin A}$ $(11)$.
Từ $(10), (11)$ suy ra $R_1 = R$. Lập luận tương tự như trên đối với các tam giác $HCA, HAB$ ta có $R_2 = R_3 = R$. Vậy ta có $R_1 = R_2 = R_3 = R$.

**Bài 9.** *Gọi $O, r$ lần lượt là tâm, bán kính đường tròn nội tiếp tam giác $ABC$. Gọi $R_1, R_2, R_3$ tương ứng là các bán kính đường tròn ngoại tiếp tam giác $OBC, OCA, OAB$. Chứng minh rằng $R_1 R_2 R_3 = 2R^2 r$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/figures/fig-04-4.svg' | relative_url }}" alt="Hình vẽ Bài 9: Tam giác ABC và tâm đường tròn nội tiếp O">
</figure>

Áp dụng định lý sin đối với tam giác $OBC$ ta có: $R_1 = \dfrac{BC}{2\sin\widehat{BOC}}$.
Do $\widehat{BOC} = 180^\circ - \dfrac{\widehat{B} + \widehat{C} }{2}$ nên
$$R_1 = \frac{BC}{2\sin\dfrac{B + C}{2} } = \frac{a}{2\cos\dfrac{A}{2} }.$$
Lập luận tương tự ta có: $R_2 = \dfrac{b}{2\cos\dfrac{B}{2} },\ R_3 = \dfrac{c}{2\cos\dfrac{C}{2} }$. Suy ra:
$$R_1 R_2 R_3 = \frac{abc}{8\cos\dfrac{A}{2}\cos\dfrac{B}{2}\cos\dfrac{C}{2} } \quad (12).$$
Áp dụng định lý sin đối cho $\triangle ABC$ từ $(12)$ ta được:
$$R_1 R_2 R_3 = \frac{R^3 \sin A \sin B \sin C}{\cos\dfrac{A}{2}\cos\dfrac{B}{2}\cos\dfrac{C}{2} } = 8R^3 \sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} \quad (13).$$
Lại có:
$$r = \frac{S}{p} = \frac{2R^2 \sin A \sin B \sin C}{R(\sin A + \sin B + \sin C)} = \frac{R\sin A \sin B \sin C}{2\cos\dfrac{A}{2}\cos\dfrac{B}{2}\cos\dfrac{C}{2} } = 4R\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} \quad (14).$$
Từ $(13)$ và $(14)$ ta được: $R_1 R_2 R_3 = 2R^2 r$ (đpcm).

## 3. Nhận dạng tam giác theo cạnh, theo góc, theo các yếu tố cạnh góc

**Bài 10.** *Tam giác $ABC$ là tam giác gì nếu thỏa mãn điều kiện:*
$$\begin{cases} a^2 = \dfrac{a^3 - b^3 - c^3}{a - b - c} \\ 2\sin A\cos C = \sin B \end{cases}$$

**Lời giải.** Ta có:
$$a^2 = \frac{a^3 - b^3 - c^3}{a - b - c} \Leftrightarrow a^3 - (b + c)a^2 = a^3 - (b + c)(b^2 - bc + c^2) \Leftrightarrow b^2 + c^2 - a^2 = bc.$$
Áp dụng định lý côsin cho $\triangle ABC$, ta có: $\cos A = \dfrac{b^2 + c^2 - a^2}{2bc} = \dfrac{bc}{2bc} = \dfrac{1}{2} \Leftrightarrow \widehat{A} = 60^\circ$ $(15)$.
Tiếp tục áp dụng định lý sin và côsin cho $\triangle ABC$, ta có:
$$2\sin A\cos C = \sin B \Leftrightarrow 2 \cdot \frac{a}{2R} \cdot \frac{a^2 + b^2 - c^2}{2ab} = \frac{b}{2R} \Leftrightarrow a^2 + b^2 - c^2 = b^2 \Leftrightarrow a = c \quad (16).$$
Từ $(15)$ và $(16)$ suy ra tam giác $ABC$ đều.

**Bài 11.** *Tam giác $ABC$ là tam giác gì nếu thỏa mãn điều kiện:*
$$\begin{cases} \sin B = (\sqrt{2} - \cos C)\sin A \\ \sin C = (\sqrt{2} - \cos B)\sin A \end{cases}$$

**Lời giải.** Áp dụng định lý côsin và định lý sin cho $\triangle ABC$, từ giả thiết ta thu được:
$$\begin{cases} b = \left(\sqrt{2} - \dfrac{a^2 + b^2 - c^2}{2ab}\right)a \\ c = \left(\sqrt{2} - \dfrac{a^2 + c^2 - b^2}{2ac}\right)a \end{cases} \Leftrightarrow \begin{cases} 3b^2 + a^2 - c^2 = 2\sqrt{2}ab \\ 3c^2 + a^2 - b^2 = 2\sqrt{2}ca \end{cases} \Leftrightarrow \begin{cases} 3b^2 + a^2 - c^2 = 2\sqrt{2}ab \\ (b - c)\bigl[\sqrt{2}(b + c) - a\bigr] = 0 \end{cases}$$
$$\Leftrightarrow \begin{cases} 3b^2 + a^2 - c^2 = 2\sqrt{2}ab \\ b = c \end{cases}\ (\text{do } \sqrt{2}(b + c) > \sqrt{2}a > a) \Leftrightarrow \begin{cases} a = \sqrt{2}b \\ b = c \end{cases} \Rightarrow \begin{cases} b^2 + c^2 = a^2 \\ b = c \end{cases}.$$
Vậy tam giác $ABC$ vuông cân tại $A$.

**Bài 12.** *Gọi $a, b, c$ là độ dài các cạnh của tam giác $ABC$ và $a^2, b^2, c^2$ là độ dài tương ứng của các cạnh của tam giác $A'B'C'$.*
- a) *Hãy xác định dạng của tam giác $ABC$.*
- b) *So sánh góc bé nhất của tam giác $ABC$ và góc bé nhất của tam giác $A'B'C'$.*

**Lời giải.**
a) Do $a^2, b^2, c^2$ là độ dài ba cạnh của tam giác $A'B'C'$ nên
$$\begin{cases} a^2 < b^2 + c^2 \\ b^2 < c^2 + a^2 \\ c^2 < a^2 + b^2 \end{cases} \Leftrightarrow \begin{cases} b^2 + c^2 - a^2 > 0 \\ c^2 + a^2 - b^2 > 0 \\ a^2 + b^2 - c^2 > 0 \end{cases} \Leftrightarrow \begin{cases} 2bc\cos A > 0 \\ 2ca\cos B > 0 \\ 2ab\cos C > 0 \end{cases} \Leftrightarrow \begin{cases} \widehat{A} < 90^\circ \\ \widehat{B} < 90^\circ \\ \widehat{C} < 90^\circ \end{cases}.$$
Vậy tam giác $ABC$ nhọn.

b) Không mất tính tổng quát ta giả sử $a \le b \le c \Rightarrow a^2 \le b^2 \le c^2$. Suy ra $\widehat{A}$ và $\widehat{A'}$ lần lượt là hai góc bé nhất của $\triangle ABC$ và $\triangle A'B'C'$. Xét:
$$\cos A' - \cos A = \frac{b^4 + c^4 - a^4}{2b^2c^2} - \frac{b^2 + c^2 - a^2}{2bc} = \frac{b^4 + c^4 - a^4 - bc(b^2 + c^2 - a^2)}{2b^2c^2} = \frac{(c^3 - b^3)(c - b) + a^2(bc - a^2)}{2b^2c^2} \ge 0$$
(do $a \le b \le c$). Suy ra $\cos A' \ge \cos A \Rightarrow \widehat{A'} \le \widehat{A}$ (do $\widehat{A}$ và $\widehat{A'}$ cùng nhọn). Vậy góc bé nhất của $\triangle ABC$ sẽ lớn hơn hoặc bằng góc bé nhất của $\triangle A'B'C'$.

## 4. Chứng minh các bất đẳng thức liên quan đến cạnh và góc trong tam giác

**Bài 13** *(TH&TT, T8/494)*. *Cho $A, B, C$ là ba góc của một tam giác không vuông $ABC$. Chứng minh rằng $\dfrac{\sin A}{\tan B} + \dfrac{\sin B}{\tan C} + \dfrac{\sin C}{\tan A} \ge \dfrac{3}{2}$.*

**Lời giải.** Áp dụng định lý sin và định lý côsin trong tam giác $ABC$ ta có:
$$\frac{\sin A}{\tan B} = \frac{\sin A \cos B}{\sin B} = \frac{\dfrac{a}{2R} \cdot \dfrac{a^2 + c^2 - b^2}{2ac} }{\dfrac{b}{2R} } = \frac{a(a^2 + c^2 - b^2)}{2abc}.$$
Tương tự ta có: $\dfrac{\sin B}{\tan C} = \dfrac{b(a^2 + b^2 - c^2)}{2abc},\ \dfrac{\sin C}{\tan A} = \dfrac{c(b^2 + c^2 - a^2)}{2abc}$.
Bất đẳng thức cần chứng minh tương đương với:
$$a(a^2 + c^2 - b^2) + b(a^2 + b^2 - c^2) + c(b^2 + c^2 - a^2) \ge 3abc$$
$$\Leftrightarrow a^3 + b^3 + c^3 + a^2b + b^2c + c^2a - (ab^2 + bc^2 + ca^2) \ge 3abc \quad (17).$$
Áp dụng BĐT Cauchy cho hai số dương ta có: $a^3 + c^2a \ge 2a^2c,\ b^3 + a^2b \ge 2b^2a,\ c^3 + b^2c \ge 2c^2b$. Suy ra:
$$\text{VT}(17) \ge a^2c + b^2a + c^2b \ge 3\sqrt[3]{a^2c \cdot b^2a \cdot c^2b} = 3abc.$$
Dấu bằng xảy ra khi tam giác $ABC$ đều.

**Bài 14.** *Chứng minh rằng trong mọi tam giác $ABC$ ta luôn có $2(a\cos A + b\cos B + c\cos C) \le a + b + c$.*

**Lời giải.** Ta sẽ chứng minh $a\cos A + b\cos B \le c$ $(18)$. Thật vậy, áp dụng định lý côsin, ta có:
$$a\cos A + b\cos B \le c \Leftrightarrow a \cdot \frac{b^2 + c^2 - a^2}{2bc} + b \cdot \frac{c^2 + a^2 - b^2}{2ca} \le c$$
$$\Leftrightarrow a^2b^2 + a^2c^2 - a^4 + a^2b^2 + b^2c^2 - b^4 \le 2abc^2 \Leftrightarrow (a^2c^2 - 2abc^2 + b^2c^2) - (a^4 - 2a^2b^2 + b^4) \le 0$$
$$\Leftrightarrow (ac - bc)^2 - (a^2 - b^2)^2 \le 0 \Leftrightarrow (a - b)^2\bigl[c^2 - (a + b)^2\bigr] \le 0 \quad \text{luôn đúng}.$$
Chứng minh tương tự ta có: $b\cos B + c\cos C \le a$ $(19)$ và $c\cos C + a\cos A \le b$ $(20)$.
Cộng theo vế các bất đẳng thức $(18), (19), (20)$ ta thu được điều phải chứng minh. Dấu bằng xảy ra khi tam giác $ABC$ đều.

**Bài 15.** *Cho tam giác $ABC$ nhọn. Chứng minh rằng*
$$\left(\frac{c}{\cos B} + \frac{b}{\cos C} - a\right)\left(\frac{a}{\cos C} + \frac{c}{\cos A} - b\right)\left(\frac{b}{\cos A} + \frac{a}{\cos B} - c\right) \ge 27abc.$$

**Lời giải.** Áp dụng định lý côsin cho $\triangle ABC$, ta có:
$$\frac{c}{\cos B} + \frac{b}{\cos C} - a = \frac{2c^2a}{a^2 + c^2 - b^2} + \frac{2b^2a}{a^2 + b^2 - c^2} - a = a\left(\frac{b^2 + c^2 - a^2}{a^2 + c^2 - b^2} + 1 + \frac{b^2 + c^2 - a^2}{a^2 + b^2 - c^2} + 1 - 1\right) = a\left(\frac{b^2 + c^2 - a^2}{a^2 + c^2 - b^2} + \frac{b^2 + c^2 - a^2}{a^2 + b^2 - c^2} + 1\right).$$
Chứng minh tương tự ta có:
$$\frac{a}{\cos C} + \frac{c}{\cos A} - b = b\left(\frac{c^2 + a^2 - b^2}{b^2 + c^2 - a^2} + \frac{a^2 + c^2 - b^2}{a^2 + b^2 - c^2} + 1\right); \qquad \frac{b}{\cos A} + \frac{a}{\cos B} - c = c\left(\frac{a^2 + b^2 - c^2}{a^2 + c^2 - b^2} + \frac{a^2 + b^2 - c^2}{b^2 + c^2 - a^2} + 1\right).$$
Đặt $x = a^2 + b^2 - c^2,\ y = b^2 + c^2 - a^2,\ z = c^2 + a^2 - b^2$. Do tam giác $ABC$ nhọn nên $x, y, z > 0$. BĐT cần chứng minh tương đương với:
$$\left(\frac{x}{y} + \frac{x}{z} + 1\right)\left(\frac{y}{z} + \frac{y}{x} + 1\right)\left(\frac{z}{x} + \frac{z}{y} + 1\right) \ge 27.$$
Áp dụng BĐT Cauchy ta có:
$$\left(\frac{x}{y} + \frac{x}{z} + 1\right)\left(\frac{y}{z} + \frac{y}{x} + 1\right)\left(\frac{z}{x} + \frac{z}{y} + 1\right) \ge 3\sqrt[3]{\frac{x^2}{yz} } \cdot 3\sqrt[3]{\frac{y^2}{zx} } \cdot 3\sqrt[3]{\frac{z^2}{xy} } = 27\ (\text{đpcm}).$$
Dấu bằng xảy ra khi $\triangle ABC$ đều.

## 5. Giải các bài toán đặt ra trong thực tiễn

**Bài 16.** *Muốn đo chiều cao của Tháp Chàm Po Klong Garai ở Ninh Thuận người ta lấy hai điểm $A$ và $B$ trên mặt đất có khoảng cách $AB = 12\text{ m}$ cùng thẳng hàng với chân $C$ của Tháp để đặt hai giác kế. Chân của giác kế có chiều cao $h = 1{,}3\text{ m}$. Gọi $D$ là đỉnh Tháp và hai điểm $A_1, B_1$ cùng thẳng hàng với $C_1$ thuộc chiều cao $CD$ của Tháp. Người ta đo được góc $\widehat{DA_1C_1} = 49^\circ$ và $\widehat{DB_1C_1} = 35^\circ$. Tính chiều cao $CD$ của Tháp.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/photos/photo-04-thap-cham.webp' | relative_url }}" alt="Tháp Chàm Po Klong Garai ở Ninh Thuận">
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/figures/fig-04-5.svg' | relative_url }}" alt="Sơ đồ đo chiều cao Tháp Chàm Po Klong Garai">
</figure>

**Lời giải.** Ta có: $\widehat{C_1DA_1} = 90^\circ - 49^\circ = 41^\circ$; $\widehat{C_1DB_1} = 90^\circ - 35^\circ = 55^\circ$ nên $\widehat{A_1DB_1} = 55^\circ - 41^\circ = 14^\circ$.
Áp dụng định lý sin đối với $\triangle A_1DB_1$, ta có:
$$\frac{A_1B_1}{\sin\widehat{A_1DB_1} } = \frac{A_1D}{\sin\widehat{A_1B_1D} } \Rightarrow A_1D = \frac{12 \cdot \sin 35^\circ}{\sin 14^\circ} \approx 28{,}45\text{ m}.$$
Xét $\triangle C_1A_1D$ vuông tại $C_1$, ta có:
$$\sin\widehat{C_1A_1D} = \frac{C_1D}{A_1D} \Rightarrow C_1D = A_1D \cdot \sin\widehat{C_1A_1D} = 28{,}45 \cdot \sin 49^\circ \approx 21{,}47\text{ m} \Rightarrow CD = C_1D + CC_1 \approx 22{,}77\text{ m}.$$

**Bài 17.** *Hai chiếc tàu thủy cùng xuất phát từ một vị trí $A$, đi thẳng theo hai hướng tạo với nhau góc $60^\circ$. Tàu $B$ chạy với tốc độ $20$ hải lí một giờ. Tàu $C$ chạy với tốc độ $15$ hải lí một giờ. Sau hai giờ, hai tàu cách nhau bao nhiêu hải lí?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/figures/fig-04-6.svg' | relative_url }}" alt="Sơ đồ hai chiếc tàu thủy xuất phát từ A tạo góc 60 độ">
</figure>

**Lời giải.** Sau $2$ giờ tàu $B$ đi được $40$ hải lí, tàu $C$ đi được $30$ hải lí. Vậy tam giác $ABC$ có $AB = 40,\ AC = 30$ và $\widehat{A} = 60^\circ$. Áp dụng định lí côsin vào tam giác $ABC$, ta có:
$$a^2 = b^2 + c^2 - 2bc\cos A = 30^2 + 40^2 - 2 \cdot 30 \cdot 40 \cdot \cos 60^\circ = 900 + 1600 - 1200 = 1300.$$
Vậy $BC = \sqrt{1300} \approx 36$ (hải lí). Sau $2$ giờ, hai tàu cách nhau khoảng $36$ hải lí.

**Bài 18** *(Đề thi chọn HSG Toán 10, Sở GD&ĐT Vĩnh Phúc năm học 2022 – 2023)*. *Trên nóc một tòa nhà có một cột ăng-ten cao $5\text{ m}$. Từ vị trí quan sát $A$ cao $7\text{ m}$ so với mặt đất, có thể nhìn thấy đỉnh $B$ và chân $C$ của cột ăng-ten lần lượt dưới góc $50^\circ$ và $40^\circ$ so với phương nằm ngang. Tính chiều cao của tòa nhà (kết quả làm tròn đến hàng phần chục).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/559/figures/fig-04-7.svg' | relative_url }}" alt="Sơ đồ đo chiều cao tòa nhà có cột ăng-ten trên nóc">
</figure>

**Lời giải.** Từ giả thiết, suy ra $\widehat{BAC} = 50^\circ - 40^\circ = 10^\circ$ và $\widehat{ABD} = 180^\circ - (\widehat{BAD} + \widehat{ADB}) = 180^\circ - (50^\circ + 90^\circ) = 40^\circ$.
Áp dụng định lí sin trong tam giác $ABC$, ta có:
$$\frac{BC}{\sin\widehat{BAC} } = \frac{AC}{\sin\widehat{ABC} } \Rightarrow AC = \frac{BC \cdot \sin\widehat{ABC} }{\sin\widehat{BAC} } = \frac{5 \cdot \sin 40^\circ}{\sin 10^\circ} \approx 18{,}5\text{ m}.$$
Trong tam giác vuông $ADC$, ta có: $\sin\widehat{CAD} = \dfrac{CD}{AC} \Rightarrow CD = AC \cdot \sin\widehat{CAD} \approx 11{,}9\text{ m}$.
Vậy $CH = CD + DH = 11{,}9 + 7 = 18{,}9\text{ m}$.

## Bài tập tự luyện

**Bài 1.** Cho tam giác $ABC$ có ba cạnh $a, b, c$ thỏa mãn $a : b : c = \sqrt{3} : \sqrt{2} : \dfrac{\sqrt{6} - \sqrt{2} }{2}$.
- a) Tính số đo các góc của tam giác $ABC$;
- b) Khi $a = 2\sqrt{3}$, tính độ dài bán kính đường tròn ngoại tiếp tam giác $ABC$.

**Bài 2.** Chứng minh rằng trong mọi tam giác $ABC$ ta luôn có:
- a) $2abc(\cos A + \cos B) = (a + b)(c + b - a)(c + a - b)$;
- b) $(b^2 - c^2)\cot A + (c^2 - a^2)\cot B + (a^2 - b^2)\cot C = 0$.

**Bài 3.** Cho tam giác $ABC$ có các góc $A, B, C$ thỏa mãn hệ thức $\sin^2 B + \sin^2 C = 2\sin^2 A$. Chứng minh $\widehat{A} \le 60^\circ$.

**Bài 4.** Cho tam giác $ABC$ thỏa mãn điều kiện $|b^2 + c^2 - a^2 + 4S| = 2\sqrt{2}bc$. Hãy tính số đo góc $A$ của tam giác $ABC$.

**Bài 5.** Cho tam giác $ABC$ có $\dfrac{1 + \cos B}{\sin B} = \dfrac{2a + c}{\sqrt{4a^2 - c^2} }$. Chứng minh tam giác $ABC$ cân.

**Bài 6.** Cho tam giác $ABC$ thỏa mãn điều kiện
$$\begin{cases} \sin A - (\sqrt{3} - 1)(\sin B + \sin C) = 0 \\ \sin A + \sin C - \sqrt{3}\sin B = 0 \end{cases}.$$
Chứng minh tam giác $ABC$ vuông. Tính số đo các góc của tam giác đó.

**Bài 7.** Cho tam giác $ABC$. Gọi $O, I$ tương ứng là tâm đường tròn ngoại tiếp, nội tiếp; $R, r$ lần lượt là bán kính đường tròn ngoại tiếp, nội tiếp tam giác. Đặt $l = IO$. Chứng minh rằng $l^2 = R^2 - 2Rr$.

**Bài 8.** Chứng minh rằng trong mọi tam giác $ABC$ ta luôn có
$$\frac{\cos A}{b\cos C + c\cos B} + \frac{\cos B}{c\cos A + a\cos C} + \frac{\cos C}{a\cos B + b\cos A} \ge \frac{1}{2}\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right).$$

**Bài 9.** Cho tam giác $ABC$ thỏa mãn
$$\frac{a^2\cos\dfrac{B - C}{2} }{2\sin\dfrac{A}{2} } + \frac{b^2\cos\dfrac{C - A}{2} }{2\sin\dfrac{B}{2} } + \frac{c^2\cos\dfrac{A - B}{2} }{2\sin\dfrac{C}{2} } = a^2 + b^2 + c^2.$$
Chứng minh tam giác $ABC$ đều.

**Bài 10.** Từ hai vị trí $A$ và $B$ của một tòa nhà, người ta quan sát đỉnh $C$ của ngọn núi. Biết rằng độ cao $AB = 70\text{ m}$, phương nhìn $AC$ tạo với phương nằm ngang góc $30^\circ$, phương nhìn $BC$ tạo với phương nằm ngang góc $15^\circ 30'$. Tính độ cao của ngọn núi so với mặt đất.
