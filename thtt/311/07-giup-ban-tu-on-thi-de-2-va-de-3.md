---
layout: thtt_article
title: "Giúp bạn tự ôn thi: Hướng dẫn giải đề tự ôn thi số 2 và Đề tự ôn thi số 3"
slug: "07-giup-ban-tu-on-thi-de-2-va-de-3"
section: "Chuẩn bị thi vào đại học"
author: "Trần Thanh Vũ (Nghệ An), Nguyễn Anh Dũng (Hà Nội)"
issue: 311
month: "05"
year: 2003
magazine_pages: "7–9"
pages: "7–9"
lang: vi
permalink: /thtt/311/07-giup-ban-tu-on-thi-de-2-va-de-3/
---

## Hướng dẫn giải đề tự ôn thi số 2
*(Đề đã đăng trong THTT số 310 tháng 4/2003)*

**Câu I.**
1) Bạn đọc tự giải.
2) Đưa phương trình về dạng $m = -x^3 + ax^2 - 4$ (1).

Xét vị trí tương đối giữa đồ thị $(\mathscr{C}_a)$ của hàm số $y = -x^3 + ax^2 - 4$ và đường thẳng $(\Delta_m)$ có phương trình $y = m$ (với $-4 < m < 0$).

Nếu $a = 0$ thì $y' = -3x^2 \le 0, \forall x$ suy ra hàm $y$ nghịch biến trên $\mathbb{R}$. Lúc đó $(\mathscr{C}_a)$ cắt $(\Delta_m)$ tại đúng $1$ điểm. Vậy $a \ne 0$. Tính $y' = -3x^2 + 2ax$. Ta có:
$$y' = 0 \iff \left[\begin{array}{l} x = 0 \\ x = 2a/3. \end{array}\right.$$
Với $a > 0$ có bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/311/figures/on-thi-2-btt.svg' | relative_url }}" alt="Bảng biến thiên Câu I.2 đề tự ôn thi số 2">
</figure>

Điều kiện để $(\Delta_m)$ (với $-4 < m < 0$) cắt $(\mathscr{C}_a)$ tại $3$ điểm phân biệt là:
$$\frac{4a^3}{27} - 4 \ge 0 \iff a \ge 3.$$
Với $a < 0$, lập bảng biến thiên thấy trường hợp này không thỏa mãn đề bài. Vậy $a \ge 3$ là các giá trị cần tìm.

**Câu II.**
1) Điều kiện: $-1 \le x, y \le 1$.
Áp dụng bất đẳng thức Bu-nhi-a-côp-xki ta có:
$$\sqrt{2} = 1 \cdot \sqrt{1 - x} + 1 \cdot \sqrt{1 - y} \le \sqrt{1 + 1}\sqrt{1 - x + 1 - y} \implies x + y \le 1. \qquad (1)$$
Tương tự:
$$\sqrt{6} = 1 \cdot \sqrt{1 + x} + 1 \cdot \sqrt{1 + y} \le \sqrt{1 + 1}\sqrt{1 + x + 1 + y} \implies x + y \ge 1. \qquad (2)$$
Từ (1) và (2) suy ra hệ có nghiệm $\iff$
$$\begin{cases} x + y = 1 \\ \sqrt{1 - x} = \sqrt{1 - y} \\ \sqrt{1 + x} = \sqrt{1 + y} \end{cases} \iff x = y = \frac{1}{2}.$$
Thử lại đúng. Vậy hệ có nghiệm duy nhất $\left(\dfrac{1}{2}, \dfrac{1}{2}\right)$.

2) Biến đổi:
$$A = \sqrt{\frac{x + 2}{x}} - \sqrt[3]{\frac{x + 3}{x}} = \left[\sqrt{1 + \frac{2}{x}} - \left(1 + \frac{1}{x}\right)\right] + \left[\left(1 + \frac{1}{x}\right) - \sqrt[3]{1 + \frac{3}{x}}\right].$$
Nhân mỗi biểu thức trong ngoặc vuông với biểu thức liên hợp được:
$$A = \frac{-\dfrac{1}{x^2}}{\sqrt{1 + \dfrac{2}{x}} + 1 + \dfrac{1}{x}} + \frac{\dfrac{3}{x^2} + \dfrac{1}{x^3}}{\left(1 + \dfrac{1}{x}\right)^2 + \left(1 + \dfrac{1}{x}\right)\sqrt[3]{1 + \dfrac{3}{x}} + \sqrt[3]{\left(1 + \dfrac{3}{x}\right)^2}}.$$
Từ đó:
$$\begin{aligned}
\lim_{x \to \infty} x^2\left[\sqrt{\frac{x + 2}{x}} - \sqrt[3]{\frac{x + 3}{x}}\right]
&= \lim_{x \to \infty} \frac{-1}{\sqrt{1 + \dfrac{2}{x}} + 1 + \dfrac{1}{x}} + \lim_{x \to \infty} \frac{3 + \dfrac{1}{x}}{\left(1 + \dfrac{1}{x}\right)^2 + \left(1 + \dfrac{1}{x}\right)\sqrt[3]{1 + \dfrac{3}{x}} + \sqrt[3]{\left(1 + \dfrac{3}{x}\right)^2}} \\
&= -\frac{1}{2} + 1 = \frac{1}{2}.
\end{aligned}$$

**Câu III.**
1) Đặt $t = \dfrac{2x + 1}{3x}$ (với $x \ge \dfrac{1}{10}$) $\implies \dfrac{2}{3} < t \le 4$ $(*)$ (lưu ý rằng hàm $t = \dfrac{2x + 1}{3x}$ nghịch biến trên $\left[\dfrac{1}{10}, +\infty\right)$, có tiệm cận ngang $t = \dfrac{2}{3}$). Phương trình đã cho trở thành:
$$\begin{aligned}
&\sin 3t + \sin t - 2\cos^2 t = 0 \\
&\iff 3\sin t - 4\sin^3 t + \sin t - 2\cos^2 t = 0 \\
&\iff 4\sin t(1 - \sin^2 t) - 2\cos^2 t = 0 \\
&\iff \cos^2 t(4\sin t - 2) = 0.
\end{aligned}$$
- Với $\cos t = 0 \implies t = \dfrac{\pi}{2} + k\pi$. Từ đó và $(*)$ suy ra $t = \dfrac{\pi}{2} \implies x = \dfrac{1}{3\pi - 4}$.
- Với $\sin t = \dfrac{1}{2} \implies \left[\begin{array}{l} t = \dfrac{\pi}{6} + 2k\pi \\ t = \dfrac{5\pi}{6} + 2k\pi. \end{array}\right.$
Từ đó và $(*)$ thì $t = \dfrac{5\pi}{6} \implies x = \dfrac{2}{5\pi - 4}$.

Vậy phương trình có nghiệm $x = \dfrac{1}{3\pi - 4};\; x = \dfrac{2}{5\pi - 4}$.

2) Ta có:
$$r_a r_b r_c = \frac{S}{p - a} \cdot \frac{S}{p - b} \cdot \frac{S}{p - c} = \frac{S^3}{(p - a)(p - b)(p - c)}$$
$$\implies (r_a r_b r_c)^2 = \frac{S^6}{(p - a)^2(p - b)^2(p - c)^2} = \frac{S^6 \cdot p^2}{S^4} = \frac{S^3 \cdot p^2}{p \cdot r} = S^3 \cdot \frac{p}{r} = \frac{S^3}{2r}(a + b + c)$$
$$= S^3\left(\operatorname{cotg}\frac{A}{2} + \operatorname{cotg}\frac{B}{2} + \operatorname{cotg}\frac{C}{2}\right) \ge 3\sqrt{3} \cdot S^3$$
$$\implies \sqrt[6]{(r_a r_b r_c)^2} \ge \sqrt[6]{3\sqrt{3}} \cdot \sqrt[6]{S^3} \implies \sqrt[3]{r_a r_b r_c} \ge \sqrt[4]{3} \cdot \sqrt{S}.$$
Vậy $\sqrt[3]{r_a r_b r_c} \ge \sqrt[4]{3} \cdot \sqrt{S}$; đẳng thức xảy ra $\iff \operatorname{cotg}\dfrac{A}{2} + \operatorname{cotg}\dfrac{B}{2} + \operatorname{cotg}\dfrac{C}{2} = 3\sqrt{3} \iff \triangle ABC$ đều (đpcm).

**Câu IV.**
1) Ta có $SHKS'$ là hình chữ nhật $\implies SS'$ song song và bằng $HK$, do đó $SDCS', SABS'$ là các hình bình hành.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/311/figures/on-thi-2-cau-4.svg' | relative_url }}" alt="Hình vẽ Câu IV.1 đề tự ôn thi số 2">
</figure>

Giả sử $SC$ cắt $DS'$ tại $E$ và $SB$ cắt $AS'$ tại $F$. Phần chung của hai hình chóp $SABCD$ và $S'ABCD$ là khối đa diện $EDC.FAB$. Gọi $V$ là thể tích của phần chung đó.

Ta có $V = V_{SABCD} - V_{SADEF}$.
Xét:
$$\frac{V_{SAEF}}{V_{SACB}} = \frac{SA \cdot SE \cdot SF}{SA \cdot SC \cdot SB} = \frac{SE}{SC} \cdot \frac{SF}{SB} = \frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4} \implies V_{SAEF} = \frac{1}{4}V_{SACB} = \frac{1}{8}V_{SABCD}.$$
Lại có:
$$\frac{V_{SADE}}{V_{SADC}} = \frac{SA \cdot SD \cdot SE}{SA \cdot SD \cdot SC} = \frac{SE}{SC} = \frac{1}{2} \implies V_{SADE} = \frac{1}{2}V_{SADC} = \frac{1}{4}V_{SABCD}.$$
Vậy $V = \left(1 - \dfrac{1}{4} - \dfrac{1}{8}\right)V_{SABCD} = \dfrac{5}{24}a^2 h$.

2) Tìm tập hợp các điểm $M$ trên đường thẳng $y = m$ từ đó kẻ được đến đường tròn $(\mathscr{C})$ có phương trình $x^2 + y^2 = 9$ hai tiếp tuyến $MA, MB$ ($A, B$ là các tiếp điểm) hợp với nhau góc $45^\circ$. Lúc đó $\widehat{AMB} = 45^\circ$ (1) hoặc $\widehat{AMB} = 135^\circ$ (2) (Bạn đọc tự vẽ hình).
- Xét $\widehat{AMB} = 45^\circ$. Trong tam giác vuông $OMB$ có $OM = \dfrac{OB}{\sin(\pi/8)} = \dfrac{3}{\sin(\pi/8)}$. Trong đó $\sin\dfrac{\pi}{8} = \sqrt{\dfrac{1 - \cos\frac{\pi}{4}}{2}} = \dfrac{1}{2}\sqrt{2 - \sqrt{2}} \implies OM = \dfrac{6}{\sqrt{2 - \sqrt{2}}}$ nên $M$ thuộc đường tròn $(\mathscr{C}_1)$ có tâm $O(0, 0)$ bán kính $R_1 = \dfrac{6}{\sqrt{2 - \sqrt{2}}}$.
- Xét $\widehat{AMB} = 135^\circ$. Tương tự như trên $M$ thuộc đường tròn $(\mathscr{C}_2)$ tâm $O(0, 0)$ bán kính $R_2 = \dfrac{6}{\sqrt{2 + \sqrt{2}}}$.

Để trên đường thẳng $y = m$ có đúng $4$ điểm thỏa mãn yêu cầu bài toán thì đường thẳng $y = m$ phải cắt $(\mathscr{C}_1)$ và $(\mathscr{C}_2)$ tại $4$ điểm phân biệt. Từ đó suy ra:
$$\frac{-6}{\sqrt{2 + \sqrt{2}}} < m < \frac{6}{\sqrt{2 + \sqrt{2}}}.$$

**Câu V.**
1) Ta có:
$$I = \int_0^1 \frac{(1 + x^4 - x^2) + x^2}{(1 + x^2)(x^4 - x^2 + 1)}\,dx = \int_0^1 \frac{dx}{1 + x^2} + \int_0^1 \frac{x^2}{1 + x^6}\,dx.$$
- Tính $I_1 = \displaystyle\int_0^1 \dfrac{dx}{1 + x^2}$. Đặt $x = \operatorname{tg} t$ ($0 \le t \le \dfrac{\pi}{4}$) $\implies dx = (1 + \operatorname{tg}^2 t)\,dt \implies I_1 = \displaystyle\int_0^{\pi/4} dt = \dfrac{\pi}{4}$.
- Tính $I_2 = \displaystyle\int_0^1 \dfrac{x^2\,dx}{1 + x^6}$. Đặt $z = x^3 \implies dz = 3x^2\,dx \implies I_2 = \dfrac{1}{3}\displaystyle\int_0^1 \dfrac{dz}{1 + z^2} = \dfrac{\pi}{12}$.

Vậy $I = I_1 + I_2 = \dfrac{\pi}{3}$.

2) Số cách chọn $3$ người bất kì: $C_{12}^3 = 220$ (cách). Số cách chọn $3$ người trong đó có ít nhất $1$ cặp là vợ chồng: $C_3^1 \cdot C_{10}^1 = 30$ (cách). Vậy số cách chọn theo yêu cầu bài toán là $220 - 30 = 190$ (cách).

*Hướng dẫn giải: TRẦN THANH VŨ (Nghệ An)*

## Đề tự ôn thi số 3
*(Thời gian làm bài: 180 phút)*

**Câu I.** Cho hàm số $y = \dfrac{x^2 - x + m}{x - 1}$ $(C_m)$ ($m \ne 0$).
1) Khảo sát hàm số với $m = 1$.
2) Tìm $m$ để đồ thị hàm số $(C_m)$ cắt trục $Ox$ tại $2$ điểm phân biệt $A, B$ sao cho các tiếp tuyến với đồ thị tại $A, B$ vuông góc với nhau.
3) Tìm $m$ để tam giác tạo bởi một tiếp tuyến bất kì của đồ thị $(C_m)$ và $2$ đường tiệm cận có diện tích nhỏ hơn $2$.

**Câu II.**
1) Chứng minh rằng nếu tam giác $ABC$ có các góc thỏa mãn điều kiện sau thì nó là tam giác đều:
$$\left(\sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2}\right)\left(\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2}\right) = \frac{3}{2}(\sin A + \sin B + \sin C).$$
2) Tìm $m$ để hai phương trình sau tương đương:
$$\frac{\sin x + \sin 2x}{\sin 3x} = -1 \quad \text{và} \quad \cos x + m\sin 2x = 0.$$

**Câu III.**
1) Giải phương trình:
$$\log_2 \frac{x^2 - x + 1}{2x^2 - 4x + 3} = x^2 - 3x + 2.$$
2) Giải bất phương trình:
$$3^x + 5^x < 2 \cdot 4^x.$$

**Câu IV.**
1) Hãy lập phương trình các cạnh của một hình vuông ngoại tiếp elip $\dfrac{x^2}{3} + y^2 = 1$.
2) Trong không gian với hệ trục tọa độ Đề-các vuông góc $Oxyz$ cho mặt phẳng $(P)$ có phương trình $x - 2y + 2z + 2 = 0$ và $2$ điểm $A(4; 1; 3)$, $B(2; -3; -1)$. Hãy tìm điểm $M$ thuộc $(P)$ sao cho $MA^2 + MB^2$ có giá trị nhỏ nhất.

**Câu V.**
1) Tính $I = \displaystyle\int_0^1 \dfrac{\ln(1 + x)}{1 + x^2}\,dx$.
2) Tìm hệ số có giá trị lớn nhất khi khai triển $\left(\dfrac{1}{2} + \dfrac{2x}{3}\right)^{10}$ ra một đa thức.

*NGUYỄN ANH DŨNG (Hà Nội)*
