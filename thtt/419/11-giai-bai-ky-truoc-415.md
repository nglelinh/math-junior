---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 415)"
slug: "11-giai-bai-ky-truoc-415"
section: "Giải bài kì trước"
author: "Việt Hải, Nguyễn Xuân Bình, Trần Hữu Nam, Phạm Thị Bạch Ngọc, Phan Thị Minh Nguyệt, Hồ Quang Vinh, Nguyễn Thanh Hồng, Nguyễn Anh Dũng, Đặng Hùng Thắng, Nguyễn Minh Hà, Nguyễn Minh Đức, Nguyễn Văn Mậu, Nguyễn Xuân Quang, Nguyễn Văn Thuận"
issue: 419
month: "05"
year: 2012
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/419/11-giai-bai-ky-truoc-415/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/419/photos/header-gbkt.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Bài T1/415

*Cho $A = \dfrac{2011^{2011}}{2012^{2012}}$ và $B = \dfrac{2011^{2011} + 2011}{2012^{2012} + 2012}$. So sánh $A$ và $B$.*

**Lời giải.** Ta giải bài toán tổng quát. Đặt $n = 2011$, khi đó cần so sánh

$$A = \frac{n^n}{(n + 1)^{n+1}} \quad \text{và} \quad B = \frac{n^n + n}{(n + 1)^{n+1} + n + 1}.$$

$$B - A = \frac{n^n(n + 1)^{n+1} + n(n + 1)^{n+1} - n^n(n + 1)^{n+1} - (n + 1)n^n}{(n + 1)^{n+1}\left((n + 1)^{n+1} + n + 1\right)}.$$

Tử số của phân số $B - A$ (với $n > 1$) bằng

$$C = n(n + 1)\left((n + 1)^n - n^{n-1}\right) > 0,$$

do đó $B > A$. $\blacksquare$

**Nhận xét.** 1) Nhiều bạn chứng tỏ $\dfrac{B}{A} > 1$ hoặc chứng minh bổ đề sau: *"Với các số dương $x, y$ mà $x < y$ thì $\dfrac{x}{y} < \dfrac{x + 1}{y + 1}$"*, rồi đặt $x = 2011^{2010}, y = 2012^{2011}$ cũng suy ra kết quả. 2) Nhiều bạn học sinh thuộc các tỉnh/thành Phú Thọ, Vĩnh Phúc, Thanh Hóa, Nghệ An, Quảng Ngãi và TP. Hồ Chí Minh có lời giải đúng.

*VIỆT HẢI*

---

## Bài T2/415

*Cho $A = \sqrt{6 + \sqrt{6 + \dots + \sqrt{6}}}$, $B = \sqrt[3]{6 + \sqrt[3]{6 + \dots + \sqrt[3]{6}}}$, $A$ và $B$ đều có $n$ dấu căn. Kí hiệu $[x]$ là số nguyên lớn nhất không vượt quá $x$. Hãy tìm $\left[\dfrac{A - B}{A + B}\right]$.*

**Lời giải.** Ta có:

Với $n = 1$ thì $A = \sqrt{6} > \sqrt{4} = 2 = \sqrt[3]{8} > \sqrt[3]{6} = B$.

Với $n \ge 2$ thì

$$A = \sqrt{6 + \sqrt{6 + \dots + \sqrt{6}}} > \sqrt{6} > \sqrt{4} = 2 \Rightarrow A > 2. \tag{1}$$

$$B = \sqrt[3]{6 + \sqrt[3]{6 + \dots + \sqrt[3]{6}}} < \underbrace{\sqrt[3]{6 + \sqrt[3]{6 + \dots + \sqrt[3]{8}}}}_{n \text{ dấu căn}} = \underbrace{\sqrt[3]{6 + \sqrt[3]{6 + \dots + \sqrt[3]{8}}}}_{n - 1 \text{ dấu căn}} = \dots = \sqrt[3]{6 + \sqrt[3]{8}} = \sqrt[3]{8} = 2 \Rightarrow B < 2. \tag{2}$$

Từ (1) và (2) suy ra $A > B \Rightarrow A - B > 0$. Vì $A > 0, B > 0$ nên $A + B > 0$ $(3)$.

Mặt khác, $(A + B) - (A - B) = 2B > 0 \Rightarrow A + B > A - B > 0$ $(4)$.

Từ (3) và (4) suy ra $0 < \dfrac{A - B}{A + B} < 1$. Vậy $\left[\dfrac{A - B}{A + B}\right] = 0$. $\blacksquare$

**Nhận xét.** 1) Một số bạn chứng minh $A > B$ bằng cách nhận xét: Nếu $a > 1$ thì $\sqrt{a} > \sqrt[3]{a}$. Có thể chứng minh được kết quả mạnh hơn $\dfrac{1}{12} < \dfrac{A - B}{A + B} < \dfrac{4}{9}$. 2) Nhiều bạn học sinh từ Phú Thọ, Hà Nội, Thanh Hóa và Quảng Ngãi có lời giải tốt.

*NGUYỄN XUÂN BÌNH*

---

## Bài T3/415

*Tìm các số tự nhiên $x, y$ thỏa mãn $x^2 - 5x + 7 = 3^y \quad (1)$.*

**Lời giải.**

- Nếu $y = 0$ thì PT (1) trở thành $x^2 - 5x + 6 = 0 \Leftrightarrow (x - 2)(x - 3) = 0 \Leftrightarrow x = 2$ hoặc $x = 3$. PT (1) có hai cặp nghiệm $(x; y)$ là $(2; 0), (3; 0)$.
- Nếu $y = 1$ thì (1) trở thành $x^2 - 5x + 4 = 0 \Leftrightarrow (x - 1)(x - 4) = 0 \Leftrightarrow x = 1$ hoặc $x = 4$. PT (1) có hai cặp nghiệm $(x; y)$ là $(1; 1), (4; 1)$.
- Nếu $y \ge 2$ thì $3^y = 3 \cdot 3^{y-1} \;\vdots\; 9$. Ta xét VT (1) theo các trường hợp số dư của $x$ khi chia cho $3$:
  - Nếu $x = 3k$ ($k \in \mathbb{N}$) thì $x^2 - 5x + 7 \not\vdots 3$ nên PT (1) vô nghiệm.
  - Nếu $x = 3k + 1$ ($k \in \mathbb{N}$) thì $x^2 - 5x + 7 = (3k + 1)^2 - 5(3k + 1) + 7 = 9k^2 - 9k + 3 \not\vdots 9$ nên PT (1) vô nghiệm.
  - Nếu $x = 3k + 2$ ($k \in \mathbb{N}$) thì $x^2 - 5x + 7 = (3k + 2)^2 - 5(3k + 2) + 7 = 9k^2 - 3k + 1 \not\vdots 3$ nên PT (1) vô nghiệm.

Vậy có bốn cặp nghiệm tự nhiên $(x; y)$ thỏa mãn PT (1) là $(2; 0), (3; 0), (1; 1), (4; 1)$. $\blacksquare$

**Nhận xét.** Nhiều bạn học sinh thuộc các tỉnh/thành Phú Thọ, Vĩnh Phúc, Hà Nội, Bắc Ninh, Nam Định, Thanh Hóa, Hà Tĩnh, Quảng Ngãi và TP. Hồ Chí Minh có lời giải tốt.

*TRẦN HỮU NAM*

---

## Bài T4/415

*Chứng minh bất đẳng thức*

$$\left(1 + \frac{1}{2}\right)\left(1 + \frac{1}{2^2}\right)\dots\left(1 + \frac{1}{2^n}\right) < 3. \tag{1}$$

**Lời giải.** Gọi vế trái của BĐT (1) là $A$.

- Với $n = 1$ thì $A = 1 + \dfrac{1}{2} < 3$ (BĐT (1) đúng).
- Với $n \ge 2$ thì $A = \dfrac{3}{2}\left(1 + \dfrac{1}{2^2}\right)\dots\left(1 + \dfrac{1}{2^n}\right)$.

**Cách 1.** Nhận xét: Với $m \in \mathbb{N}^*, m \ge 2$ thì

$$1 + \frac{1}{2^m} < \frac{1}{2} \cdot \frac{2^m - 1}{2^{m-1} - 1}. \tag{2}$$

Thật vậy, xét hiệu

$$\frac{1}{2} \cdot \frac{2^m - 1}{2^{m-1} - 1} - \left(1 + \frac{1}{2^m}\right) = \frac{2^m - 1}{2^m - 2} - 1 - \frac{1}{2^m} = \frac{1}{2^m(2^{m-1} - 1)} > 0 \quad (\text{do } m \ge 2).$$

Do đó suy ra BĐT (2) được chứng minh. Áp dụng BĐT (2) với $m = 2, 3, \dots, n$ ta được

$$A < \frac{3}{2}\left(\frac{1}{2} \cdot \frac{2^2 - 1}{2 - 1}\right)\left(\frac{1}{2} \cdot \frac{2^3 - 1}{2^2 - 1}\right)\dots\left(\frac{1}{2} \cdot \frac{2^n - 1}{2^{n-1} - 1}\right) = \frac{3}{2} \cdot \frac{1}{2^{n-1}} \cdot \frac{(2^2 - 1)(2^3 - 1)\dots(2^n - 1)}{(2 - 1)(2^2 - 1)\dots(2^{n-1} - 1)} = 3 \cdot \frac{2^n - 1}{2^n} < 3 \cdot 1 = 3 \text{ (đpcm)}.$$

**Cách 2.** Nhận xét: Với $m \in \mathbb{N}^*, m \ge 2$ thì

$$2^m \ge m^2 - 1. \tag{3}$$

Ta chứng minh nhận xét trên bằng phương pháp quy nạp toán học. Ta có $2^2 > 2^2 - 1$; $2^3 = 3^2 - 1$ (luôn đúng). Giả sử $2^k \ge k^2 - 1$ (với $k \ge 3$) ta sẽ chứng minh rằng $2^{k+1} \ge (k + 1)^2 - 1$. Thật vậy:

$$2^{k+1} = 2 \cdot 2^k \ge 2(k^2 - 1) = (k^2 + 2k + 1) + (k^2 - 2k - 3) = (k + 1)^2 + (k - 1)^2 - 2 \ge (k + 1)^2 + 1.$$

Theo nguyên lí quy nạp, suy ra BĐT (3) đã được chứng minh. Từ (3) $\Leftrightarrow 1 + \dfrac{1}{2^m} \le 1 + \dfrac{1}{m^2 - 1} = \dfrac{m^2}{m^2 - 1} \Leftrightarrow 1 + \dfrac{1}{2^m} \le \dfrac{m^2}{(m - 1)(m + 1)}$ $(4)$.

Áp dụng BĐT (4) với $m = 2, 3, \dots, n$, ta có

$$A < \frac{3}{2} \cdot \frac{2^2}{1 \cdot 3} \cdot \frac{3^2}{2 \cdot 4} \dots \frac{n^2}{(n - 1)(n + 1)} = \frac{3n}{n + 1} < \frac{3(n + 1)}{n + 1} = 3 \text{ (đpcm)}. \quad \blacksquare$$

**Nhận xét.** 1) Với trường hợp $n \ge 2$ ta có thể dùng nhận xét: Nếu $0 < x < 1, 0 < y < 1$ thì $1 + x < \dfrac{1}{1 - x}$ và $(1 - x)(1 - y) > 1 - x - y$ để đánh giá $A < 3$. Đa số bài giải của các bạn theo một trong hai cách trên. Tuy nhiên, nhiều bạn lập luận thiếu chặt chẽ và không chứng minh nhận xét đưa ra. 2) Tuyên dương các bạn có lời giải tốt từ Vĩnh Phúc, Thanh Hóa và Quảng Ngãi.

*PHẠM THỊ BẠCH NGỌC*

---

## Bài T5/415

*Cho hình bình hành $ABCD$. Trên các đường thẳng $AB$ và $BC$ lấy các điểm tương ứng $H$ và $K$, sao cho các tam giác $KAB$ và $HCB$ cân ($KA = AB, HC = CB$). Chứng minh rằng:*

1. *Tam giác $KDH$ cân.*
2. *Các tam giác $KAB, BCH, KDH$ đồng dạng với nhau.*

**Lời giải.** Ta chứng minh cho trường hợp hình bình hành $ABCD$ có dạng như ở hình vẽ bên ($H$ nằm trên đoạn $AB$, $K$ nằm ngoài đoạn $BC$), các trường hợp khác chứng minh tương tự.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/419/figures/fig-11-t5.svg' | relative_url }}" alt="Hình vẽ Bài T5/415">
</figure>

a) Do tứ giác $ABCD$ là hình bình hành nên $AD = BC$, lại có $HC = BC$ nên $AD = HC$, suy ra $AHCD$ là hình thang cân. Do đó $AC = DH \quad (1)$.

Tương tự, vì $AK = AB = CD$ nên $ACKD$ là hình thang cân, suy ra $AC = DK \quad (2)$.

Từ (1) và (2) suy ra $DH = DK$ hay tam giác $DHK$ cân tại $D$.

b) Do hai hình thang cân $AHCD$ và $ACKD$ nội tiếp được nên năm điểm $A, H, C, K, D$ nằm trên một đường tròn. Do đó

$$\widehat{DKH} = \widehat{DCH} = \widehat{CHB} = \widehat{CBH}.$$

Ba tam giác cân $KAB, BCH, KDH$ có góc ở đáy bằng nhau, do đó chúng đồng dạng. $\blacksquare$

**Nhận xét.** Có rất nhiều bạn đã giải đúng bài này. Tuyên dương hai bạn học sinh lớp 7 có lời giải tốt (Thanh Hóa, Tiền Giang).

*PHAN THỊ MINH NGUYỆT*

---

## Bài T6/415

*Cho tam giác $ABC$ với $a = BC, b = CA, c = AB$. Gọi $A_1$ là trung điểm cạnh $BC$ và $O, I$ lần lượt là tâm đường tròn ngoại tiếp, nội tiếp của tam giác. Chứng minh rằng nếu $AA_1$ vuông góc với $OI$ thì $\min(b, c) \le a \le \max(b, c)$.*

**Lời giải.** Không mất tính tổng quát, giả sử $b \ge c$. Từ $AA_1 \perp OI$ suy ra

$$OA^2 - OA_1^2 = IA^2 - IA_1^2. \tag{1}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/419/figures/fig-11-t6.svg' | relative_url }}" alt="Hình vẽ Bài T6/415">
</figure>

Gọi $R, r$ theo thứ tự là bán kính đường tròn ngoại tiếp, nội tiếp tam giác $ABC$. Ta có:

$$OA^2 = R^2; \qquad OA_1^2 = R^2 - \frac{a^2}{4}; \qquad IA^2 = r^2 + (p - a)^2 \quad (p \text{ là nửa chu vi tam giác } ABC);$$

$$IA_1^2 = ID^2 + DA_1^2 = r^2 + \left(\frac{a}{2} - \frac{a + c - b}{2}\right)^2 = r^2 + \left(\frac{b - c}{2}\right)^2.$$

Từ (1) có

$$R^2 - \left(R^2 - \frac{a^2}{4}\right) = r^2 + (p - a)^2 - \left(r^2 + \frac{(b - c)^2}{4}\right) \Leftrightarrow \frac{a^2}{4} = \left(\frac{b + c - a}{2}\right)^2 - \frac{(b - c)^2}{4}$$

$$\Leftrightarrow 4bc = 2a(b + c) \Leftrightarrow \frac{2}{a} = \frac{1}{b} + \frac{1}{c}. \tag{2}$$

Từ (2) suy ra $\dfrac{2}{\min(b, c)} \ge \dfrac{2}{a} \ge \dfrac{2}{\max(b, c)}$. Do đó $\min(b, c) \le a \le \max(b, c)$ (đpcm). $\blacksquare$

**Nhận xét.** 1) Để đi đến hệ thức (2) chúng ta cũng có thể sử dụng các hệ thức vectơ $a\overrightarrow{OA} + b\overrightarrow{OB} + c\overrightarrow{OC} = (a + b + c)\overrightarrow{OI}$; $2\overrightarrow{AA_1} = \overrightarrow{AB} + \overrightarrow{AC} = (\overrightarrow{OB} + \overrightarrow{OC} - 2\overrightarrow{OA})$ và $\overrightarrow{OI} \cdot \overrightarrow{AA_1} = 0$. 2) Nhiều bạn học sinh từ Hà Nội, Vĩnh Phúc, Hưng Yên, Thái Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Ngãi và Đồng Nai có lời giải đúng và gọn.

*HỒ QUANG VINH*

---

## Bài T7/415

*Cho các số thực $x, y, z$ thỏa mãn*

$$\begin{cases} \sqrt{x}\sin\alpha + \sqrt{y}\cos\alpha - \sqrt{z} = -2\sqrt{2(x + y + z)} \\ 2x + 2y - 13\sqrt{z} = 7 \end{cases}$$

*$\pi \le \alpha \le \dfrac{3\pi}{2}$. Hãy tính $(x + y)z$.*

**Lời giải.** Do $\pi \le \alpha \le \dfrac{3\pi}{2}$ nên $\cos\alpha \le 0, \sin\alpha \le 0$. Sử dụng BĐT Bunyakovsky, ta thấy

$$\left(\sqrt{x}(-\sin\alpha) + \sqrt{y}(-\cos\alpha) + \sqrt{z}\right)^2 \le (x + y + z)(\sin^2\alpha + \cos^2\alpha + 1) = 2(x + y + z).$$

Từ đó suy ra $\sqrt{x}\sin\alpha + \sqrt{y}\cos\alpha - \sqrt{z} \ge -\sqrt{2(x + y + z)}$.

*(Lưu ý theo Nhận xét của Tòa soạn: đề in đúng trong mục "Problems in this issue" có vế phải là $-\sqrt{2(x+y+z)}$).* Đẳng thức xảy ra khi và chỉ khi

$$\frac{\sqrt{x}}{\sin\alpha} = \frac{\sqrt{y}}{\cos\alpha} = -\sqrt{z}.$$

Suy ra $x = z\sin^2\alpha, \; y = z\cos^2\alpha$, do đó $x + y = z$. Thay vào PT thứ hai của hệ ta được $z = 49$.

Vậy $(x + y)z = 49^2 = 2401$. $\blacksquare$

**Nhận xét.** 1) Do sơ suất nên đề bài trong phần tiếng Việt in nhầm (đề bài ghi trong mục "Problems in this issue" in đúng). Rất mong các bạn thông cảm. 2) Tuyên dương các bạn từ Hưng Yên, Hà Nội, Thái Bình và Nghệ An đã sửa lại đề bài và có lời giải tốt.

*NGUYỄN THANH HỒNG*

---

## Bài T8/415

*Giải hệ phương trình*

$$\begin{cases} \log_2 x = 2^{y+2} & (1) \\ 4\sqrt{1 + x} + xy\sqrt{4 + y^2} = 0. & (2) \end{cases}$$

**Lời giải.** Điều kiện $x > 0$. Từ (2) suy ra $y < 0$ (nếu $y \ge 0$ thì VT(2) $> 0$).

Ta biến đổi phương trình (2): $4\sqrt{1 + x} = -xy\sqrt{4 + y^2} > 0$, bình phương hai vế ta được

$$16(1 + x) = x^2 y^2(4 + y^2) \Leftrightarrow 4x^2 y^2 - 16x + x^2 y^4 - 16 = 0 \Leftrightarrow (xy^2 - 4)(4x + xy^2 + 4) = 0$$

$$\Leftrightarrow xy^2 - 4 = 0 \Leftrightarrow x = \frac{4}{y^2} \tag{3}$$

(do $x > 0$ nên $4x + xy^2 + 4 > 0$). Thay (3) vào (1) ta được

$$\log_2 \frac{4}{y^2} = 2^{y+2}. \tag{4}$$

Vì $y < 0$, nên PT(4) tương đương với

$$4 \cdot 2^y + 2\log_2(-y) - 2 = 0. \tag{5}$$

Nhận thấy $y = -1$ là một nghiệm của PT (5). Xét hàm số $f(y) = 4 \cdot 2^y + 2\log_2(-y) - 2$. Ta có

$$f'(y) = 4 \cdot 2^y \ln 2 + \frac{2}{(-y)\ln 2} > 0 \quad (\forall y < 0),$$

nên hàm số $f(y)$ đồng biến khi $y < 0$. Do đó PT (4) có nghiệm duy nhất $y = -1$. Với $y = -1$, suy ra $x = \dfrac{4}{y^2} = 4$.

Thử lại, ta thấy $(x; y) = (4; -1)$ thỏa mãn hệ phương trình trong đầu bài. Vậy hệ đã cho có nghiệm duy nhất $(x; y) = (4; -1)$. $\blacksquare$

**Nhận xét.** 1) Có thể suy ra (3) bằng cách khác: Với $x > 0, y < 0$, PT(2) viết thành

$$\frac{4}{x}\sqrt{1 + x} = -y\sqrt{4 + y^2} \Leftrightarrow \frac{2}{\sqrt{x}}\sqrt{4 + \left(\frac{2}{\sqrt{x}}\right)^2} = (-y)\sqrt{4 + (-y)^2} \Leftrightarrow f\!\left(\frac{2}{\sqrt{x}}\right) = f(-y)$$

với $f(t) = t\sqrt{4 + t^2}$. Vì $f'(t) = \dfrac{2(t^2 + 2)}{\sqrt{4 + t^2}} > 0$, hàm số $f(t)$ đồng biến khi $t > 0$, ta được $\dfrac{2}{\sqrt{x}} = -y \Rightarrow (3)$. 2) Nhiều bạn từ Cao Bằng, Bắc Ninh, Hải Dương, Nghệ An, Quảng Ngãi, Bình Định, Tiền Giang, Đồng Tháp và Bến Tre có lời giải tốt.

*NGUYỄN ANH DŨNG*

---

## Bài T9/415

*Ta gọi một bộ số nguyên tố đẹp khi tích của các số nguyên tố này bằng 10 lần tổng của chúng. Hãy tìm tất cả các bộ số nguyên tố đẹp nói trên. (Các số trong bộ không nhất thiết phải phân biệt).*

**Lời giải.** *(Theo bạn Trần Quang Toản, 11T, THPT chuyên Quảng Bình).*

Dễ thấy bộ số nguyên tố đẹp phải chứa số $2$ và $5$. Giả sử $p_1 \le p_2 \le \dots \le p_n$ là các số còn lại trong bộ. Ta có

$$10 p_1 \dots p_n = 10(7 + p_1 + \dots + p_n) \Leftrightarrow p_1 \dots p_n = 7 + p_1 + \dots + p_n. \tag{1}$$

Ta có với $x \ge 2, y \ge 2$ thì $xy \ge x + y$. Do đó bằng quy nạp dễ thấy $x_1 \dots x_k \ge x_1 + \dots + x_k$ với $x_i \ge 2$ ($i = 1, 2, \dots, k$). Vậy

$$p_1 + \dots + p_n + 7 = p_1 \dots p_n \ge (p_1 + \dots + p_{n-1}) p_n \Leftrightarrow s + p_n + 7 \ge s p_n \quad (\text{ở đó } s = p_1 + \dots + p_{n-1})$$

$$\Leftrightarrow (p_n - 1)(s - 1) \le 8. \tag{2}$$

Do $s \ge 2$ nên từ (2) suy ra $p_n - 1 \le 8$ nên $p_n \in \{2; 3; 5; 7\}$.

- Với $p_n = 2$ thì (1) viết thành $2n + 7 = 2^n$, vô lí.
- Với $p_n = 3$ thì $s - 1 \le 4 \Rightarrow s \le 5 \Rightarrow s \in \{2; 3; 4; 5\}$. Từ đó $\{p_1, \dots, p_{n-1}\}$ chỉ có thể là $\{2\}, \{3\}, \{2; 2\}, \{2; 3\}$. Kiểm tra các bộ này, ta thấy không có bộ nào thỏa mãn (1).
- Với $p_n = 5$ thì $s \le 3 \Rightarrow s \in \{2; 3\}$. Từ đó $\{p_1, \dots, p_{n-1}\}$ chỉ có thể là $\{2\}, \{3\}$. Kiểm tra các bộ này ta thấy bộ $\{3\}$ thỏa mãn (1). *(Với $p_n = 7$ thì $6(s - 1) \le 8 \Rightarrow s \le 2 \Rightarrow \{p_1\} = \{2\}$, nhưng $2 \cdot 7 = 14 \ne 7 + 2 + 7 = 16$, loại).*

Vậy bộ số nguyên tố đẹp cần tìm là $(2; 3; 5; 5)$ và các hoán vị của chúng. $\blacksquare$

**Nhận xét.** Các bài gửi đến đều có lời giải đúng. Hoan nghênh các bạn THCS từ Thanh Hóa, Phú Thọ và Vĩnh Phúc đã tham gia giải và có lời giải đúng.

*ĐẶNG HÙNG THẮNG*

---

## Bài T10/415

*Cho năm điểm $A, B, C, D$ và $E$ cùng nằm trên một đường tròn (các điểm được liệt kê theo chiều kim đồng hồ). Gọi $M, N, P$ và $Q$ theo thứ tự là hình chiếu vuông góc của $E$ xuống các đường thẳng $AB, BC, CD$ và $DA$. Chứng minh rằng bốn đường thẳng $MN, NP, PQ$ và $QM$ là tiếp tuyến của một parabol có tiêu điểm là $E$.*

**Lời giải.** Trước hết, ta cần có hai bổ đề.

**Bổ đề 1.** *Cho năm điểm $A, B, C, D, E$ cùng thuộc một đường tròn. Các điểm $M, N, P, Q$ theo thứ tự là hình chiếu vuông góc của $E$ trên các đường thẳng $AB, BC, CD, DA$. Khi đó hình chiếu vuông góc của $E$ trên các đường thẳng $MN, NP, PQ, QM$ cùng thuộc một đường thẳng.*

Phép chứng minh bổ đề 1 chính là lời giải bài toán T7/351 (TH&TT số 355, tháng 1.2007).

**Bổ đề 2.** *Cho điểm $F$ và đường thẳng $(\Delta)$ không đi qua $F$. Parabol $(P)$ nhận $F$ là tiêu điểm và $(\Delta)$ là đường chuẩn. Nếu $M$ thuộc $(\Delta)$ thì đường trung trực của $FM$ tiếp xúc với $(P)$.*

Phép chứng minh bổ đề 2 khá đơn giản, bạn đọc tự chứng minh.

**Trở lại giải bài toán T10/415.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/419/figures/fig-11-t10.svg' | relative_url }}" alt="Hình vẽ Bài T10/415">
</figure>

Gọi $X, Y, Z, T$ theo thứ tự là hình chiếu của $E$ trên các đường thẳng $MQ, MN, NP, PQ$. Theo bổ đề 1 thì $X, Y, Z, T$ cùng thuộc một đường thẳng, kí hiệu là $(d)$.

Gọi $(\Delta)$ là ảnh của $(d)$ qua phép vị tự tâm $E$ tỉ số $2$. Gọi $(P)$ là parabol nhận $E$ là tiêu điểm và $(\Delta)$ là đường chuẩn. Đặt $X' = EX \cap (\Delta)$. Đương nhiên $MQ$ là trung trực của $EX'$.

Do đó, theo bổ đề 2 thì $MQ$ tiếp xúc với $(P)$. Tương tự $NP, PQ, NM$ cũng tiếp xúc với $(P)$.

Tóm lại $MN, NP, PQ, QM$ cùng tiếp xúc với parabol $(P)$ (có tiêu điểm là $E$). $\blacksquare$

**Nhận xét.** Tuyên dương các bạn có lời giải tốt từ Thanh Hóa, Nghệ An và Bến Tre.

*NGUYỄN MINH HÀ*

---

## Bài T11/415

*Cho dãy số $(a_n)$ được xác định bởi $a_1 = 1$, $a_{n+1} = \dfrac{1}{a_1 + \dots + a_n} - \sqrt{2}$, $n = 1, 2, \dots$. Hãy tìm giới hạn của dãy số $(b_n)$ với $b_n = a_1 + a_2 + \dots + a_n$.*

**Lời giải.** Nhận xét:

- Với $n \in \mathbb{N}^*$, ta có $b_{n+1} = a_1 + a_2 + \dots + a_n + a_{n+1} = b_n + \dfrac{1}{b_n} - \sqrt{2}$, $b_1 = 1$.
- Với bất kì $x \in \mathbb{R}^+$, ta có $x + \dfrac{1}{x} \ge 2$. Do đó, chứng minh bằng quy nạp theo $n$ ta thấy $b_n \ge 2 - \sqrt{2}, \; \forall n \in \mathbb{N}^*$.
- Với $0 < x < y \le 1$,

$$x + \frac{1}{x} - \left(y + \frac{1}{y}\right) = (x - y) - \left(\frac{1}{y} - \frac{1}{x}\right) = (x - y)\left(1 - \frac{1}{xy}\right) > 0,$$

nên $x + \dfrac{1}{x} > y + \dfrac{1}{y} \Rightarrow f(x) > f(y)$, trong đó ta kí hiệu $f(x) = x + \dfrac{1}{x} - \sqrt{2}$ ($x > 0$).

Ta có $b_2 = f(b_1) = 2 - \sqrt{2}$; $f\!\left(\dfrac{1}{\sqrt{2}}\right) = \dfrac{1}{\sqrt{2}}$;

$$b_3 = f(b_2) = 2 - \sqrt{2} + \frac{1}{2 - \sqrt{2}} - \sqrt{2} = 2 - \sqrt{2} + \frac{2 + \sqrt{2}}{4 - 2} - \sqrt{2} = 3 - \frac{3}{2}\sqrt{2} = 3\left(1 - \frac{\sqrt{2}}{2}\right) < 3(1 - 0{,}7) = 0{,}9 < 1 = b_1.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/419/figures/fig-11-t11.svg' | relative_url }}" alt="Trục số Bài T11/415">
</figure>

Từ các nhận xét trên suy ra $b_2 < b_4 < \dfrac{1}{\sqrt{2}}$; do $b_2 = f(b_1), b_4 = f(b_3), f\!\left(\dfrac{1}{\sqrt{2}}\right) = \dfrac{1}{\sqrt{2}}$ và $b_1 > b_3 > \dfrac{1}{\sqrt{2}} \dots$

Như vậy ta có $b_2 < b_4 < b_6 < \dots < \dfrac{1}{\sqrt{2}}$, $b_1 > b_3 > b_5 > \dots > \dfrac{1}{\sqrt{2}}$.

Kí hiệu $p = \lim_{n \to +\infty} b_{2n}$, $q = \lim_{n \to +\infty} b_{2n-1}$. Ta suy ra $p \le \dfrac{1}{\sqrt{2}} \le q$, do $b_{n+1} = b_n + \dfrac{1}{b_n} - \sqrt{2}, n \in \mathbb{N}^*$.

Cho $n$ chẵn, $n \to +\infty$ ta được $q = p + \dfrac{1}{p} - \sqrt{2} \Rightarrow pq = p^2 - \sqrt{2}p + 1 \quad (1)$.

Cho $n$ lẻ, $n \to +\infty \Rightarrow p = q + \dfrac{1}{q} - \sqrt{2} \Rightarrow pq = q^2 - \sqrt{2}q + 1 \quad (2)$.

Từ (1) và (2) suy ra $(p^2 - q^2) - \sqrt{2}(p - q) = 0 \Leftrightarrow (p - q)(p + q - \sqrt{2}) = 0$.

Chú ý, nếu $p + q - \sqrt{2} = 0$ thì $q = \sqrt{2} - p$. Thay vào (1) ta có

$$p(\sqrt{2} - p) = p^2 - \sqrt{2}p + 1 \Leftrightarrow 2p^2 - 2\sqrt{2}p + 1 = 0 \Leftrightarrow (\sqrt{2}p - 1)^2 = 0 \Leftrightarrow p = \frac{1}{\sqrt{2}} \Rightarrow q = \sqrt{2} - \frac{1}{\sqrt{2}} = \frac{1}{\sqrt{2}}.$$

Như vậy ta luôn có $p = q = \dfrac{1}{\sqrt{2}}$. Hệ quả là $\displaystyle\lim_{n \to +\infty} b_n = \dfrac{1}{\sqrt{2}}$. $\blacksquare$

**Nhận xét.** Đây là bài toán giới hạn dạng cơ bản. Lời giải trên không phải dùng đến công cụ đạo hàm để khảo sát hàm số. Nhiều bạn học sinh từ Hà Nội, Hưng Yên, Vĩnh Phúc, Nghệ An, Bình Phước và Đồng Nai có lời giải tốt.

*NGUYỄN MINH ĐỨC*

---

## Bài T12/415

*Gọi $\alpha, \beta$ là hai nghiệm thực phân biệt của phương trình $4x^2 - 4tx - 1 = 0$ ($t$ là tham số thực) và hàm số $f(x) = \dfrac{2x - t}{x^2 + 1}$ xác định trên đoạn $[\alpha; \beta]$. Xét hàm số $g(t) = \max_{x \in [\alpha; \beta]} f(x) - \min_{x \in [\alpha; \beta]} f(x)$. Chứng minh rằng với $a, b, c \in \left(0; \dfrac{\pi}{2}\right)$ thỏa mãn $\sin a + \sin b + \sin c = 1$ ta có bất đẳng thức*

$$\frac{1}{g(\tan a)} + \frac{1}{g(\tan b)} + \frac{1}{g(\tan c)} < \frac{3\sqrt{6}}{4}.$$

**Lời giải.** Nhận xét rằng $f(x)$ là hàm đơn điệu tăng trên đoạn $[\alpha; \beta]$. Thật vậy, khi $\alpha \le x_1 < x_2 \le \beta$, ta có

$$f(x_2) - f(x_1) = \frac{2x_2 - t}{x_2^2 + 1} - \frac{2x_1 - t}{x_1^2 + 1} = \frac{(x_2 - x_1)\left(t(x_2 + x_1) - 2x_1 x_2 + 2\right)}{(x_1^2 + 1)(x_2^2 + 1)} > 0$$

nên hàm số $f(x)$ là hàm đơn điệu tăng trên đoạn $[\alpha; \beta]$.

Theo định lí Viète ta có $\alpha + \beta = t; \; \alpha\beta = -\dfrac{1}{4}$ nên

$$g(t) = f(\beta) - f(\alpha) = \frac{(\beta - \alpha)(t(\alpha + \beta) - 2\alpha\beta + 2)}{(\alpha^2 + 1)(\beta^2 + 1)} = \frac{\sqrt{t^2 + 1}\left(t^2 + \dfrac{5}{2}\right)}{t^2 + \dfrac{25}{16}} = \frac{8\sqrt{t^2 + 1}(2t^2 + 5)}{16t^2 + 25}.$$

Vì vậy

$$g(\tan a) = \frac{8\sqrt{\tan^2 a + 1}(2\tan^2 a + 5)}{16\tan^2 a + 25} = \frac{\dfrac{8}{\cos a}\left(\dfrac{2}{\cos^2 a} + 3\right)}{\dfrac{16}{\cos^2 a} + 9} = \frac{\dfrac{16}{\cos a} + 24\cos a}{16 + 9\cos^2 a}.$$

Do đó $g(\tan a) \ge \dfrac{2\sqrt{16 \cdot 24}}{16 + 9\cos^2 a} = \dfrac{16\sqrt{6}}{16 + 9\cos^2 a}$.

Cùng với hai BĐT tương tự, ta được

$$\frac{1}{g(\tan a)} + \frac{1}{g(\tan b)} + \frac{1}{g(\tan c)} \le \frac{1}{16\sqrt{6}}\left(16 \cdot 3 + 9(\cos^2 a + \cos^2 b + \cos^2 c)\right) = \frac{1}{16\sqrt{6}}\left(75 - 9(\sin^2 a + \sin^2 b + \sin^2 c)\right).$$

Từ $a, b, c \in \left(0; \dfrac{\pi}{2}\right)$ và $\sin a + \sin b + \sin c = 1$ ta có $3(\sin^2 a + \sin^2 b + \sin^2 c) \ge (\sin a + \sin b + \sin c)^2 = 1$ *(dấu bằng trong BĐT tổng thể không xảy ra đồng thời với $\dfrac{16}{\cos a} = 24\cos a$ tại $\sin a = \sin b = \sin c = \dfrac{1}{3}$)*, suy ra

$$\frac{1}{g(\tan a)} + \frac{1}{g(\tan b)} + \frac{1}{g(\tan c)} < \frac{3\sqrt{6}}{4}. \quad \blacksquare$$

**Nhận xét.** Đây là một bài toán về bất đẳng thức hàm thuộc dạng không quen thuộc ở bậc phổ thông, nên có ít bạn tham gia giải. Đây là bài lấy từ *China Mathematical Competition, Problem 15*, năm 2004. Đa số các bạn đều giải tương tự như cách đã trình bày ở trên. Tuyên dương các bạn có lời giải đúng từ Vĩnh Phúc, Hà Nội, Hưng Yên, Thái Bình, Đồng Nai, Bình Phước, Bình Định và Nghệ An.

*NGUYỄN VĂN MẬU*

---

## Bài L1/415

*Một vùng từ trường đều với cảm ứng từ $B = 2 \cdot 10^{-4}\,\text{T}$ nằm trong miền giới hạn bởi hai mặt phẳng song song với các đường sức từ và cách nhau đoạn $b = 15\,\text{cm}$. Từ vị trí cách mặt giới hạn vùng từ trường đoạn $a = 3\,\text{cm}$, một electron được bắn về phía vùng từ trường với vận tốc $\vec{v}$ có phương vuông góc với các đường sức từ và hợp với mặt giới hạn vùng từ trường góc $\alpha = 45^\circ$ như hình vẽ. Biết khối lượng và điện tích của electron lần lượt là $m = 9{,}1 \cdot 10^{-31}\,\text{kg}$ và $e = -1{,}6 \cdot 10^{-19}\,\text{C}$. Bỏ qua tác dụng của trọng trường. Tính độ lớn vận tốc của electron để nó:*

a) *Ra khỏi vùng từ trường theo phương vuông góc với mặt giới hạn vùng từ trường.*
b) *Có thể quay trở về vị trí ban đầu. Điều kiện của $b$ khi đó là gì?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/419/figures/fig-11-l1-de.svg' | relative_url }}" alt="Hình vẽ đề bài L1/415">
  <figcaption>Hình vẽ đề bài L1/415</figcaption>
</figure>

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/419/figures/fig-11-l1-giai.svg' | relative_url }}" alt="Hình vẽ lời giải Bài L1/415">
  <figcaption>Hình vẽ lời giải L1/415</figcaption>
</figure>

Khi electron vào vùng từ trường nó sẽ chuyển động theo quỹ đạo tròn với lực hướng tâm là lực Lo-ren-xơ. Bán kính quỹ đạo tròn xác định bởi

$$|e|Bv = \frac{mv^2}{R} \Rightarrow R = \frac{mv}{|e|B}. \tag{1}$$

a) Để electron ra khỏi vùng từ trường theo phương vuông góc mặt giới hạn thì nó phải chuyển động theo cung tròn $CD$ có tâm là $O_1$ như hình vẽ. Bán kính quỹ đạo của electron khi đó là

$$R_1 = O_1 C = \frac{CE}{\cos\alpha} = \frac{b}{\cos\alpha}. \tag{2}$$

Từ (1) và (2) suy ra vận tốc của electron là

$$v = \frac{|e|Bb}{m\cos\alpha}.$$

Thay số tính được $v = 7{,}46 \cdot 10^6\,(\text{m/s})$.

b) Để electron trở về vị trí ban đầu thì quỹ đạo phải đối xứng, nghĩa là nó phải chuyển động theo cung tròn $CFG$ có tâm là $O_2$ như hình vẽ. Bán kính quỹ đạo của electron khi đó là

$$R_2 = O_2 C = \frac{O_2 H}{\cos\alpha} = \frac{AH}{\cos\alpha} = \frac{a}{\cos\alpha}. \tag{3}$$

Từ (1) và (3) suy ra vận tốc của electron là

$$v = \frac{|e|Ba}{m\cos\alpha}.$$

Thay số tính được $v = 1{,}49 \cdot 10^6\,(\text{m/s})$.

Để electron có thể chuyển động theo cung tròn $CFG$ như thế thì $b$ phải không nhỏ hơn đoạn $CF$, tức là

$$b \ge CF = O_2 F + O_2 H = \frac{a}{\cos\alpha} + a = a\left(1 + \frac{1}{\cos\alpha}\right).$$

Thay số ta được $b \ge 7{,}24\,(\text{cm})$. $\blacksquare$

**Nhận xét.** Tuyên dương các bạn có lời giải đúng từ Bắc Ninh, Nam Định, Hà Nam, Nghệ An, Thái Bình, Quảng Bình và Đồng Tháp.

*NGUYỄN XUÂN QUANG*

---

## Bài L2/415

*Cho bảy điện trở giống hệt nhau, mỗi cái có giá trị là $R$, được mắc theo sơ đồ như hình vẽ. Đặt giữa $A$ và $B$ một điện áp $U$ có giá trị không đổi.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/419/figures/fig-11-l2-a.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/415">
  <figcaption>Sơ đồ mạch điện đề bài L2/415</figcaption>
</figure>

a) *Mắc giữa $C$ và $B$ một vôn kế lí tưởng thì vôn kế chỉ $12\,\text{V}$.*
b) *Thay vôn kế bằng một ampe kế lí tưởng thì ampe kế chỉ $4\,\text{A}$.*

*Hãy xác định $U$ và $R$.*

**Lời giải.**

a) Từ hình vẽ của đề bài và các dữ liệu đã cho, ta có $R_{AD} = \dfrac{2R}{3}$.

Dòng điện qua mạch chính là

$$I = \frac{U}{R_{AD} + R_{DB}} = \frac{U}{\dfrac{2R}{3} + R} = \frac{3U}{5R}.$$

Từ đó $U_{CD} = \dfrac{1}{2}U_{AD} = \dfrac{1}{2} I R_{AD} = \dfrac{1}{2} \cdot \dfrac{3U}{5R} \cdot \dfrac{2R}{3} = \dfrac{U}{5}$; $U_{DB} = IR = \dfrac{3U}{5R} \cdot R = \dfrac{3U}{5}$.

Do đó $U_{CB} = U_{CD} + U_{DB} = \dfrac{U}{5} + \dfrac{3U}{5} = \dfrac{4U}{5} = 12\,(\text{V})$. Suy ra $U = 15\,(\text{V})$.

b) Sơ đồ mạch điện được mắc lại như hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/419/figures/fig-11-l2-b.svg' | relative_url }}" alt="Sơ đồ mạch điện mắc lại câu b Bài L2/415">
  <figcaption>Sơ đồ mạch điện mắc lại ở câu b</figcaption>
</figure>

Từ hình vẽ ta có $\left\{\left[(R_3 \text{ nt } R_4) \parallel (R_5 \text{ nt } R_6)\right] \text{ nt } (R_2 \parallel R_7)\right\} \parallel R_1$.

Dễ dàng tính được $R_{AD} = R; \; R_{DB} = 0{,}5R$.

$$\frac{1}{R_{AB}} = \frac{1}{R + 0{,}5R} + \frac{1}{R} = \frac{2{,}5}{1{,}5R} \Rightarrow R_{AB} = 0{,}6R.$$

Cường độ dòng điện qua mạch chính bằng $I = \dfrac{U}{R_{AB}} = \dfrac{15}{0{,}6R} = \dfrac{25}{R}$.

Gọi $I'$ là cường độ dòng điện qua mạch $ADB$, ta có $I' = \dfrac{U}{R_{AD} + R_{DB}} = \dfrac{15}{R + 0{,}5R} = \dfrac{10}{R}$.

Do $R_2 = R_7 = R$ nên $I_2 = I_7 = \dfrac{I'}{2} = \dfrac{5}{R}$.

Vậy $I_G = I - I_7 = \dfrac{25}{R} - \dfrac{5}{R} = \dfrac{20}{R} = 4\,(\text{A})$, suy ra $R = 5\,(\Omega)$. $\blacksquare$

**Nhận xét.** Tuyên dương các bạn có lời giải tốt từ Vĩnh Phúc, Bắc Ninh, Hà Nam, Nam Định, Hưng Yên, Thái Bình, Thanh Hóa, Nghệ An, Đồng Tháp và Quảng Bình.

*NGUYỄN VĂN THUẬN*
