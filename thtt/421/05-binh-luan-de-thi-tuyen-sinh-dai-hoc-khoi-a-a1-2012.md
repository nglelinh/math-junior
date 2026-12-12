---
layout: thtt_article
title: "Bình luận về Đề thi tuyển sinh vào Đại học khối A – A1 năm 2012"
slug: "05-binh-luan-de-thi-tuyen-sinh-dai-hoc-khoi-a-a1-2012"
section: "Chuẩn bị thi vào đại học"
author: "Thanh Loan (Hải Dương), Nguyễn Phúc (Nghệ An), Nguyễn Minh Nhiên (Bắc Ninh)"
issue: 421
month: "07"
year: 2012
magazine_pages: "6–8"
pages: "6–8"
lang: vi
permalink: /thtt/421/05-binh-luan-de-thi-tuyen-sinh-dai-hoc-khoi-a-a1-2012/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/421/photos/header-chuan-bi-thi-dh.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

> **LTS.** Đề thi tuyển sinh vào Đại học khối A và khối A1 năm nay phù hợp với Chương trình và Cấu trúc đề thi tuyển sinh của Bộ Giáo dục và Đào tạo đã ban hành. Kiến thức trong đề được rải đều theo ba năm học. Một số câu trong đề mang tính chất phân loại học sinh, chẳng hạn **Câu 3**, **Câu 5** ý thứ hai, **Câu 6**, **Câu 7a**. Dưới đây là phần hướng dẫn và nhận xét một số câu tương đối khó trong đề thi của các Thầy cô giáo: *Thanh Loan (Hải Dương)*, *Nguyễn Phúc (Nghệ An)*, *Nguyễn Minh Nhiên (Bắc Ninh)*.

## CÂU 3

*Giải hệ phương trình*

$$\begin{cases} x^3 - 3x^2 - 9x + 22 = y^3 + 3y^2 - 9y \\ x^2 + y^2 - x + y = \dfrac{1}{2} \end{cases} \qquad (x, y \in \mathbb{R}).$$

**Hướng dẫn.** Đặt $y = -z$ thì HPT trở thành đối xứng với $x$ và $z$:

$$\begin{cases} x^3 + z^3 - 3(x^2 + z^2) - 9(x + z) + 22 = 0 \\ x^2 + z^2 - (x + z) = \dfrac{1}{2} \end{cases} \qquad \text{(I)}$$

Đặt $u = x + z$, $v = xz$ thì hệ (I) trở thành

$$\begin{cases} u^3 - 3uv - 3u^2 + 6v - 9u + 22 = 0 & (1) \\ u^2 - 2v - u = \dfrac{1}{2} & (2) \end{cases}$$

Từ (2) suy ra $v = \dfrac{2u^2 - 2u - 1}{4}$, rồi thay vào (1) dẫn đến $2u^3 - 6u^2 + 45u - 82 = 0$

$$\Leftrightarrow (u - 2)(2u^2 - 2u + 41) = 0 \Leftrightarrow u = 2 \quad (\text{Do } 2u^2 - 2u + 41 > 0 \text{ với } \forall u).$$

Suy ra $v = \dfrac{3}{4}$. Dẫn đến $\begin{cases} x + z = 2 \\ xz = \dfrac{3}{4} \end{cases}$.

Tìm được $(x; z) = \left(\dfrac{3}{2}; \dfrac{1}{2}\right)$, $(x; z) = \left(\dfrac{1}{2}; \dfrac{3}{2}\right)$.

Vậy HPT có các nghiệm $(x; y)$ là $\left(\dfrac{3}{2}; -\dfrac{1}{2}\right)$, $\left(\dfrac{1}{2}; -\dfrac{3}{2}\right)$. $\blacksquare$

**Nhận xét.** Để làm bài này, thí sinh phải đặt $y = -z$ đưa về hệ đối xứng, rồi sử dụng phương pháp thế. Ta có thể giải bằng phương pháp hàm số như sau: Viết HPT thành

$$\begin{cases} (x - 1)^3 - 12(x - 1) = (y + 1)^3 - 12(y + 1) & (3) \\ \left(x - \dfrac{1}{2}\right)^2 + \left(y + \dfrac{1}{2}\right)^2 = 1 & (4) \end{cases}$$

Từ (4) suy ra $\left|x - \dfrac{1}{2}\right| \le 1;\; \left|y + \dfrac{1}{2}\right| \le 1 \Leftrightarrow -\dfrac{3}{2} \le x - 1 \le \dfrac{1}{2};\; -\dfrac{1}{2} \le y + 1 \le \dfrac{3}{2}$.

Xét hàm số $f(t) = t^3 - 12t$ có $f'(t) = 3(t^2 - 4) < 0$ với $t \in (-2; 2)$ suy ra $f(t)$ là hàm số nghịch biến. Do đó $(3) \Leftrightarrow x - 1 = y + 1 \Leftrightarrow y = x - 2$.

**Bài luyện tập.** *Giải hệ phương trình*

a) $\begin{cases} x^3 + 2x^2 - 5x - 4 = \dfrac{1}{y^3} \\ x^2 + \dfrac{1}{y^2} - x + \dfrac{1}{y} = 2. \end{cases}$

b) $\begin{cases} x^6 - y^3 + x^2 - 9y^2 - 30 = 28y \\ \sqrt{2x + 3} + x = y. \end{cases}$

## CÂU 6

*Cho các số thực $x, y, z$ thỏa mãn $x + y + z = 0$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = 3^{|x - y|} + 3^{|y - z|} + 3^{|z - x|} - \sqrt{6x^2 + 6y^2 + 6z^2}.$$

**Hướng dẫn.**

*Cách 1.* Đặt $a = |x - y|$, $b = |y - z|$, $c = |z - x|$ thì $a \ge 0$, $b \ge 0$, $c \ge 0$ và $a + b = |x - y| + |y - z| \ge |x - y + y - z| = |z - x| = c$; $b + c \ge a$; $a + c \ge b$.

Từ $x + y + z = 0$ suy ra $x^2 + y^2 + z^2 = -2(xy + yz + zx)$. Do đó

$$6x^2 + 6y^2 + 6z^2 = 4x^2 + 4y^2 + 4z^2 - 4(xy + yz + zx) = 2\bigl((x - y)^2 + (y - z)^2 + (z - x)^2\bigr) = 2(a^2 + b^2 + c^2).$$

Từ $a + b \ge c$, $b + c \ge a$, $a + c \ge b$ suy ra

$$(a + b)c + (b + c)a + (c + a)b \ge c^2 + a^2 + b^2 \Leftrightarrow (a + b + c)^2 \ge 2(a^2 + b^2 + c^2) \Leftrightarrow a + b + c \ge \sqrt{2(a^2 + b^2 + c^2)}.$$

Suy ra $P = 3^a + 3^b + 3^c - \sqrt{2(a^2 + b^2 + c^2)} \ge 3^a + 3^b + 3^c - (a + b + c)$.

Xét hàm số $f(t) = 3^t - t$ với $t \ge 0$, ta có $f'(t) = 3^t \ln 3 - 1 > 0$ nên $f(t)$ đồng biến trên $[0; +\infty)$, suy ra $f(t) \ge f(0) \Leftrightarrow 3^t - t \ge 1,\; \forall t \ge 0$.

Do đó $P \ge 1 + 1 + 1 = 3$; $\min P = 3$ khi và chỉ khi $a = b = c = 0 \Leftrightarrow x = y = z = 0$.

*Cách 2.* Do vai trò $x, y, z$ như nhau, giả sử $x \ge y \ge z$. Thay $z = -x - y$ vào $P$ ta được

$$P = 3^{x - y} + 3^{x + 2y} + 3^{2x + y} - \sqrt{12(x^2 + xy + y^2)}.$$

Áp dụng BĐT $3^t \ge t + 1$ với $t \ge 0$ ta có

$$P \ge x - y + x + 2y + 2x + y + 3 - \sqrt{12(x^2 + xy + y^2)} = 4x + 2y + 3 - \sqrt{12(x^2 + xy + y^2)}.$$

Ta sẽ chứng minh rằng

$$4x + 2y \ge \sqrt{12(x^2 + xy + y^2)} \Leftrightarrow x^2 + xy - 2y^2 \ge 0 \Leftrightarrow (x - y)(x + 2y) \ge 0 \Leftrightarrow (x - y)(y - z) \ge 0 \text{ (luôn đúng)}.$$

Vậy $P \ge 3$. $\blacksquare$

**Nhận xét.** Đây là câu phân loại khó nhất của đề thi, đòi hỏi thí sinh phải biết đánh giá nhờ vào BĐT $3^t \ge t + 1,\; \forall t \ge 0$. Ngoài ra phải biết biến đổi dựa vào tính chất của giá trị tuyệt đối.

**Bài luyện tập.** *Xét các số thực $x, y, z$ thỏa mãn $x + y + z = 0$. Tìm giá trị nhỏ nhất của biểu thức*

$$Q = |2x - y| + |2y - z| + |2z - x| - \ln\left(\sqrt{14(x^2 + y^2 + z^2)} + 1\right).$$

## CÂU 5

*Cho hình chóp $S.ABC$ có đáy là tam giác đều cạnh $a$. Hình chiếu vuông góc của $S$ trên mặt phẳng $(ABC)$ là điểm $H$ thuộc cạnh $AB$ sao cho $HA = 2HB$. Góc giữa đường thẳng $SC$ và mặt phẳng $(ABC)$ bằng $60^\circ$. Tính thể tích khối chóp $S.ABC$ và tính khoảng cách giữa hai đường thẳng $SA$ và $BC$ theo $a$.*

**Hướng dẫn.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/421/figures/05-dh-khoi-a-cau5.svg' | relative_url }}" alt="Hình chóp S.ABC — Câu 5 đề thi ĐH khối A-A1 năm 2012">
</figure>

- Áp dụng định lí côsin cho tam giác $BHC$, ta có

$$CH^2 = BH^2 + BC^2 - 2BH \cdot BC \cdot \cos 60^\circ = \frac{a^2}{9} + a^2 - 2 \cdot \frac{a}{3} \cdot \frac{a}{2} = \frac{7a^2}{9}.$$

Do đó $CH = \dfrac{a\sqrt{7}}{3}$. Chú ý rằng $\widehat{SCH} = 60^\circ$, ta thấy $SH = CH \cdot \tan 60^\circ = \dfrac{a\sqrt{21}}{3}$.

Vậy $V_{S.ABC} = \dfrac{1}{3} SH \cdot S_{ABC} = \dfrac{a^3\sqrt{7}}{12}$.

- Trong mặt phẳng $(ABC)$, qua $A$ kẻ đường thẳng $(\Delta)$ song song với $BC$, kẻ $HI \perp (\Delta)$. Ta thấy $AI \perp (SHI)$. Trong tam giác vuông $SHI$ kẻ $HK \perp SI$, khi đó dễ thấy $HK \perp (SIA)$. Ta có

$$d(SA, BC) = d(B; (SIA)) = \frac{3}{2} d(H; (SIA)) = \frac{3}{2} HK \qquad (1)$$

Xét tam giác vuông $HIA$ với $\widehat{HAI} = 60^\circ$, ta có $HI = HA \cdot \sin 60^\circ = \dfrac{2a}{3} \cdot \dfrac{\sqrt{3}}{2} = \dfrac{a\sqrt{3}}{3}$.

Từ $\dfrac{1}{HK^2} = \dfrac{1}{SH^2} + \dfrac{1}{HI^2} \Rightarrow HK = \dfrac{SH \cdot HI}{\sqrt{SH^2 + HI^2}} = \dfrac{a\sqrt{42}}{12}$ (2).

Từ (1) và (2) suy ra $d(SA, BC) = \dfrac{a\sqrt{42}}{8}$. $\blacksquare$

**Nhận xét.** Câu 5 này cùng dạng với câu IV trong Đề thi tuyển sinh vào Đại học Khối A năm 2011. Ở ý thứ nhất, yêu cầu thí sinh phải tính được độ dài đường cao $SH$ theo $a$. Để làm được điều này chúng ta phải tìm được độ dài đoạn thẳng $CH$ và thông qua sự kiện: tam giác $SHC$ là tam giác nửa đều.

2) Ở ý thứ hai, để tìm được $d(SA, BC)$ cần chú ý $d(H, (SIA)) = \dfrac{2}{3} d(B; (SIA))$. Ngoài cách giải trên, có thể tính gián tiếp $d(SA, BC)$ qua công thức $V_{S.ABC} = \dfrac{1}{6} SA \cdot BC \cdot d(SA, BC) \cdot \sin\alpha$ (trong đó $\alpha$ là góc giữa hai đường thẳng $SA$ và $BC$). Hoặc dựng hình thoi $ACBD$ và tính

$$d(SA, BC) = d(BC, (SAD)) = d(B, (SAD)) = \frac{3V_{SABD}}{S_{SAD}} = \frac{3V_{SABC}}{S_{SAD}}.$$

Cũng có thể giải ý này bằng phương pháp tọa độ.

**Bài luyện tập.** *Cho hình chóp tứ giác đều $S.ABCD$, đáy $ABCD$ là hình vuông cạnh $a$, cạnh bên bằng $a\sqrt{2}$.*

a) *Tìm thể tích khối chóp $S.ABCD$.*

b) *Tìm khoảng cách giữa đường thẳng $AB$ và mặt phẳng $(SCD)$.*

c) *Tìm khoảng cách giữa hai đường thẳng $SC$ và $AB$.*

## CÂU 7a

*Trong mặt phẳng với hệ tọa độ $Oxy$, cho hình vuông $ABCD$. Gọi $M$ là trung điểm của cạnh $BC$, $N$ là điểm trên cạnh $CD$ sao cho $CN = 2ND$. Giả sử $M\left(\dfrac{11}{2}; \dfrac{1}{2}\right)$ và đường thẳng $AN$ có phương trình $2x - y - 3 = 0$. Tìm tọa độ đỉnh $A$.*

**Hướng dẫn.** Giả sử cạnh hình vuông $ABCD$ là $a$.

Từ định lí Pythagore tìm được $AM = \dfrac{a\sqrt{5}}{2}$; $AN = \dfrac{a\sqrt{10}}{3}$; $MN = \dfrac{5a}{6}$.

Từ định lí côsin cho tam giác $AMN$ ta có

$$\cos\widehat{MAN} = \frac{AM^2 + AN^2 - MN^2}{2AM \cdot AN} = \frac{\sqrt{2}}{2} \Rightarrow \widehat{MAN} = 45^\circ \qquad (*)$$

Đường thẳng $AM$ có PT dạng

$$mx + ny - \frac{11}{2}m - \frac{1}{2}n = 0 \quad (m^2 + n^2 \ne 0).$$

Từ $(*)$ có $\cos\widehat{MAN} = \dfrac{|2m - n|}{\sqrt{5(m^2 + n^2)}} = \dfrac{\sqrt{2}}{2} \Leftrightarrow 2X^2 - 8X - 3 = 0$ (trong đó $X = \dfrac{m}{n}$). *(Lưu ý: theo phép biến đổi đúng từ $\dfrac{|2X-1|}{\sqrt{5(X^2+1)}} = \dfrac{\sqrt{2}}{2}$ ta có $3X^2 - 8X - 3 = 0$, giải PT tìm được $X = 3$, $X = -\dfrac{1}{3}$).*

Giải PT trên tìm được $X = 3$, $X = -\dfrac{1}{3}$.

- Với $X = 3$, giải hệ PT $\begin{cases} 2x - y - 3 = 0 \\ 3x + y - 17 = 0 \end{cases}$ ta được $A(4; 5)$.
- Với $X = -\dfrac{1}{3}$, giải hệ PT $\begin{cases} 2x - y - 3 = 0 \\ x - 3y - 4 = 0 \end{cases}$ ta được $A(1; -1)$. $\blacksquare$

**Nhận xét.** Mấu chốt của câu này, với lời giải trên là phải chỉ ra được $\widehat{MAN} = 45^\circ$ từ giả thiết $M$ là trung điểm của $BC$ và $N$ là điểm trên cạnh $CD$ sao cho $CN = 2ND$. Sau đó quy về bài toán quen thuộc: Lập phương trình đường thẳng đi qua một điểm cho trước và tạo với một đường thẳng cho trước một góc cho trước.

**Bài luyện tập.** *Trong mặt phẳng với hệ tọa độ $Oxy$, cho hình vuông $ABCD$. Gọi $M$ là trung điểm $BC$, $N$ là điểm trên cạnh $CD$ sao cho $CN = 2ND$. Giả sử $M\left(\dfrac{11}{2}; \dfrac{1}{2}\right)$ và đường thẳng $AN$ có phương trình $2x - y - 3 = 0$. Gọi $P$ là giao điểm của $AN$ với đường chéo $BD$. Lập phương trình đường thẳng $MP$ và tìm tọa độ điểm $P$.*

## CÂU 9b

*Cho số phức $z$ thỏa mãn* $\dfrac{5(\bar{z} + i)}{z + 1} = 2 - i$. *Tính môđun của số phức $w = 1 + z + z^2$.*

**Hướng dẫn.** Đặt $z = a + bi$ ($a, b \in \mathbb{R}$) ta có

$$5(a - bi + i) = (2 - i)(a + bi + 1) \Leftrightarrow (3a - b - 2) + (a - 7b + 6)i = 0 \Leftrightarrow \begin{cases} 3a - b - 2 = 0 \\ a - 7b + 6 = 0 \end{cases} \Leftrightarrow \begin{cases} a = 1 \\ b = 1. \end{cases}$$

Do đó $z = 1 + i$, $z^2 = 2i \Rightarrow w = 2 + 3i$.

Vậy $|w| = \sqrt{2^2 + 3^2} = \sqrt{13}$. $\blacksquare$

**Bài luyện tập.** *Tìm số phức $z$ có môđun nhỏ nhất sao cho $|z| = |\bar{z} - 3 + 4i|$.*
