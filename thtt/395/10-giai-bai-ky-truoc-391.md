---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 391)"
slug: "10-giai-bai-ky-truoc-391"
section: "Giải bài kì trước"
author: "Ban Biên tập Toán học và Tuổi trẻ"
issue: 395
month: "05"
year: 2010
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/395/10-giai-bai-ky-truoc-391/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/395/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

### Bài T1/391

*Có tồn tại hay không số nguyên dương $k$ sao cho $2^k + 3^k$ là số chính phương?*

**Lời giải.**

*Bổ đề 1.* Số chính phương không thể có tận cùng là $2, 3, 7, 8$.

*Bổ đề 2.* Số chính phương chia cho $3$ không thể có số dư là $2$.

*(Các bạn tự chứng minh hai Bổ đề trên).*

Giả sử tồn tại $k \in \mathbb{N}^*$ sao cho $2^k + 3^k$ là số chính phương. Đặt $k = 4t + r$ với $t \in \mathbb{N}$, $r \in \{0, 1, 2, 3\}$ thì số đang xét có dạng
$$A = 2^k + 3^k = 2^{4t+r} + 3^{4t+r} = 16^t \cdot 2^r + 81^t \cdot 3^r.$$

Xét bốn trường hợp xảy ra:
- Với $r = 0$ thì $t \in \mathbb{N}^*$ và số $A = 16^t + 81^t$ có tận cùng là $7$, trái với Bổ đề 1 ở trên.
- Với $r = 2$ thì số $A = 16^t \cdot 4 + 81^t \cdot 9$ có tận cùng là $3$, trái với Bổ đề 1 ở trên.
- Với $r = 1$ thì số $A = 16^t \cdot 2 + 81^t \cdot 3 = (3m + 1)\cdot 2 + 3n$ ($m, n \in \mathbb{N}$) chia cho $3$ dư $2$, trái với Bổ đề 2 ở trên.
- Với $r = 3$ thì số $A = 16^t \cdot 8 + 81^t \cdot 27 = (3u + 1)(3 \times 2 + 2) + 3v$ ($u, v \in \mathbb{N}$) chia cho $3$ dư $2$, trái với Bổ đề 2 ở trên.

Vậy không tồn tại số nguyên dương $k$ nào để số $A = 2^k + 3^k$ là số chính phương. $\blacksquare$

*Nhận xét.* 1) Cách khác: Với $r = 1$ và $r = 3$ thì $A$ chia cho $4$ dư $3$ nên $A$ cũng không là số chính phương.  
2) Các bạn có lời giải đúng tiêu biểu đến từ Phú Thọ (*Nguyễn Đình Mậu, Nguyễn Thị Thanh Huyền*), Vĩnh Phúc (*Nguyễn Tuấn Huy, Tạ Quang Quyết, ...*), Hà Nội (*Vũ Tuấn Hiền*), Nghệ An (*Trịnh Thị Mỹ Ngọc, ...*).  
*NGUYỄN VIỆT HẢI*

### Bài T2/391

*Cho tam giác $ABC$ có $M$ là trung điểm của cạnh $BC$, $AB = 5\text{ cm}$, $AM = 6\text{ cm}$ và $AC = 13\text{ cm}$. Đường thẳng qua $B$ và vuông góc với $BC$ cắt đường thẳng $AM$ ở $D$. Đường thẳng qua $C$ và vuông góc với $BC$ cắt đường thẳng $AB$ ở $E$. Chứng minh rằng $CD$ vuông góc với $ME$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/395/figures/10-t2-391.svg' | relative_url }}" alt="Hình vẽ Bài T2/391">
  <figcaption>Hình vẽ Bài T2/391</figcaption>
</figure>

Trên tia đối của $MA$ lấy điểm $F$ sao cho $MF = MA$. Gọi $K$ là giao điểm của các đường thẳng $AM$ và $CE$. Dễ thấy
$$\triangle AMB = \triangle FMC \text{ (c.g.c)} \quad (1)$$
$$\triangle BMD = \triangle CMK \text{ (g.c.g)} \quad (2)$$

Từ $(1)$ suy ra $AB = FC = 5\text{ cm}$; kết hợp với $AC = 13\text{ cm}$ (gt) và $AF = 2AM = 12\text{ cm}$ suy ra $AC^2 = AF^2 + FC^2$ nên $\triangle AFC$ vuông tại $F$ (theo định lí Pythagore đảo). Do đó $\widehat{AFC} = 90^\circ = \widehat{BAM}$. Suy ra $KA$ là đường cao của $\triangle BEK$ $(3)$.

Từ giả thiết ta thấy $BC$ cũng là đường cao của $\triangle BEK$ $(4)$.

Từ $(3)$ và $(4)$ suy ra $EM \perp BK$ $(5)$.

Từ $(2)$ suy ra $MD = MK \Rightarrow \triangle CMD = \triangle BMK$ (c.g.c) $\Rightarrow \widehat{MCD} = \widehat{MBK} \Rightarrow CD \parallel BK$ $(6)$.

Từ $(5)$ và $(6)$ suy ra $CD \perp ME$ (đpcm). $\blacksquare$

*Nhận xét.* 1) Đây là bài toán cơ bản, mấu chốt của nó là phát hiện được $\triangle ABM$ vuông ở $A$. Lời giải trên gợi ý cho chúng ta thêm một phương pháp chứng minh hai đường thẳng vuông góc với nhau, đó là sử dụng tính chất: Trong tam giác ba đường cao đồng quy.  
2) Các bạn có lời giải tốt đến từ Thái Nguyên (*Bùi Xuân Trường*) và Phú Thọ (*Lê Minh Hoàng, Hà Ngô Hùng, Dương Mạnh Tùng*).  
*NGUYỄN XUÂN BÌNH*

### Bài T3/391

*Tìm các số thực $a, b$ thỏa mãn điều kiện $a + b = \dfrac{\sqrt[4]{8}}{2}$ và $A = a^4 - 6a^2b^2 + b^4$ là số nguyên dương.*

**Lời giải.** Ta có
$$\begin{aligned}
A &= (a^2 + b^2)^2 - 8a^2b^2 = \left((a + b)^2 - 2ab\right)^2 - 8a^2b^2 \\
&= \left(\frac{1}{\sqrt{2}} - 2ab\right)^2 - 8a^2b^2 = \frac{1}{2} - \frac{4}{\sqrt{2}}ab - 4a^2b^2 \\
&= 1 - \left(\frac{1}{\sqrt{2}} + 2ab\right)^2 \le 1.
\end{aligned}$$

Mà $A$ là số nguyên dương nên $A = 1$. Rõ ràng $A = 1 \Leftrightarrow \begin{cases} a + b = \dfrac{\sqrt[4]{8}}{2} \\ ab = -\dfrac{1}{2\sqrt{2}}. \end{cases}$

Giải ra ta được
$$\begin{cases} a = \dfrac{(1 + \sqrt{3})\sqrt[4]{8}}{4} \\[6pt] b = \dfrac{(1 - \sqrt{3})\sqrt[4]{8}}{4} \end{cases} \quad \text{hoặc} \quad \begin{cases} a = \dfrac{(1 - \sqrt{3})\sqrt[4]{8}}{4} \\[6pt] b = \dfrac{(1 + \sqrt{3})\sqrt[4]{8}}{4}. \end{cases} \quad \blacksquare$$

*Nhận xét.* Các bạn có lời giải tốt hơn cả đến từ Vĩnh Phúc (*Nguyễn Minh Hiếu*), Bắc Ninh (*Đinh Thị Thu Trang*), Hà Nội (*Trần Tuấn Nghĩa*), Thanh Hóa (*Bùi Thanh Tùng*), Nghệ An (*Lê Đình Tài*).  
*TRẦN HỮU NAM*

### Bài T4/391

*Giả sử $O$ là trung điểm của đoạn thẳng $AB = 2a$. Trên nửa mặt phẳng bờ $AB$ dựng các tia $Ax, By$ cùng vuông góc với $AB$. Trên tia $Ax$ lấy điểm $M$, trên tia $By$ lấy điểm $N$ sao cho $MN = AM + BN$. Gọi $H$ là hình chiếu vuông góc của $O$ trên $MN$. Xác định vị trí của $M$ và $N$ để diện tích tam giác $HAB$ lớn nhất.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/395/figures/10-t4-391.svg' | relative_url }}" alt="Hình vẽ Bài T4/391">
  <figcaption>Hình vẽ Bài T4/391</figcaption>
</figure>

Gọi $I$ là trung điểm của $MN$ thì $OI$ là đường trung bình của hình thang vuông $AMNB$. Do đó
$$OI = \frac{1}{2}(AM + BN) = \frac{1}{2}MN = MI$$
suy ra $\triangle IMO$ cân tại $I \Rightarrow \widehat{IMO} = \widehat{IOM}$, mà $\widehat{IOM} = \widehat{OMA}$ (so le trong) nên $\widehat{IMO} = \widehat{OMA}$, từ đó hai tam giác vuông $AMO$ và $HMO$ bằng nhau, suy ra $OH = OA = a$.

Gọi $HK$ là đường cao của $\triangle HAB$ thì $HK \le HO = a$, do đó
$$S_{HAB} = \frac{1}{2}HK\cdot AB \le \frac{1}{2}HO\cdot AB = a^2.$$
Đẳng thức xảy ra khi $HO \perp AB \Leftrightarrow MN \parallel AB \Leftrightarrow AM = BN = a$.

Vậy khi $AM = BN = a$ thì diện tích tam giác $HAB$ lớn nhất và bằng $a^2$. $\blacksquare$

*Nhận xét.* 1) Mấu chốt của bài toán trên là chứng minh $\triangle AMO = \triangle HMO$. Để chứng minh điều đó, có bạn lấy điểm $H'$ sao cho $H'M = MA$ rồi chứng tỏ $H'$ trùng $H$; có bạn kéo dài $MO$ cắt đường thẳng $BN$ ở $P$ rồi chứng tỏ $\triangle NMP$ cân tại $N$; có bạn chứng minh phản chứng rằng nếu $MH > MA$ thì $MN > MA + NB$... Các cách giải đó đều tốt.  
2) Nhiều bạn ở Phú Thọ, Vĩnh Phúc, Hà Nội, Hải Dương, Hải Phòng, Nam Định, Thanh Hóa, Nghệ An, Huế, Khánh Hòa, Quảng Ngãi có lời giải tốt.  
*PHAN THỊ MINH NGUYỆT*

### Bài T5/391

*Không sử dụng các công thức lượng giác, chứng minh các đẳng thức sau:*
1) $\cos 36^\circ \cdot \cos 72^\circ = \dfrac{1}{4}$;
2) $\tan 36^\circ \cdot \tan 72^\circ = \sqrt{5}$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/395/figures/10-t5-391.svg' | relative_url }}" alt="Hình vẽ Bài T5/391">
  <figcaption>Hình vẽ Bài T5/391</figcaption>
</figure>

Dựng tam giác $ABC$ có $AB = AC = b$, $BC = a$ và $\widehat{BAC} = 36^\circ$. Khi đó $\widehat{ABC} = \widehat{ACB} = 72^\circ$. Kẻ đường phân giác trong $BM$ của $\triangle ABC$ (hình vẽ), ta có $\widehat{ABM} = 36^\circ \Rightarrow \triangle ABM$ cân tại $M$. Kẻ $MK \perp AB \Rightarrow AK = KB = \dfrac{b}{2}$.

Mặt khác, $\widehat{BMC} = \widehat{BAM} + \widehat{ABM} = 72^\circ \Rightarrow \triangle BMC$ cân tại $B \Rightarrow AM = MB = BC = a$.

Kẻ $AH \perp BC \Rightarrow H$ là trung điểm $BC$. Xét $\triangle AKM$ có
$$\cos 36^\circ = \frac{AK}{AM} = \frac{b}{2a}; \quad \tan 36^\circ = \frac{KM}{AK} = \frac{2KM}{b}.$$
Xét $\triangle ABH$ có
$$\cos 72^\circ = \frac{BH}{AB} = \frac{a}{2b}; \quad \tan 72^\circ = \frac{AH}{HB} = \frac{2AH}{a}.$$

Từ đó ta có:
1) $\cos 36^\circ \cdot \cos 72^\circ = \dfrac{b}{2a}\cdot\dfrac{a}{2b} = \dfrac{1}{4}$.
2) $\tan^2 36^\circ \cdot \tan^2 72^\circ = \dfrac{16KM^2\cdot AH^2}{a^2b^2} \quad (1)$.

Sử dụng định lí Pythagore ta có
$$KM^2 = AM^2 - AK^2 = \frac{4a^2 - b^2}{4} \quad (2), \qquad AH^2 = AB^2 - HB^2 = \frac{4b^2 - a^2}{4} \quad (3).$$

Mặt khác, vì $BM$ là phân giác trong góc $ABC$, ta có
$$\frac{MA}{MC} = \frac{BA}{BC} \Leftrightarrow \frac{a}{b - a} = \frac{b}{a} \Leftrightarrow a^2 = b^2 - ab \Leftrightarrow 5a^2 = (2b - a)^2 \Rightarrow a\sqrt{5} = 2b - a \Rightarrow \frac{a}{b} = \frac{\sqrt{5} - 1}{2}.$$
Suy ra $\dfrac{a^2}{b^2} = \dfrac{3 - \sqrt{5}}{2}$; $\dfrac{b^2}{a^2} = \dfrac{3 + \sqrt{5}}{2}$ $(4)$.

Từ $(1), (2), (3)$ và $(4)$ suy ra
$$\tan^2 36^\circ \cdot \tan^2 72^\circ = \frac{(4a^2 - b^2)(4b^2 - a^2)}{a^2b^2} = \left(4\frac{a^2}{b^2} - 1\right)\left(4\frac{b^2}{a^2} - 1\right) = (5 - 2\sqrt{5})(5 + 2\sqrt{5}) = 5.$$
Vậy $\tan 36^\circ \cdot \tan 72^\circ = \sqrt{5}$. $\blacksquare$

*Nhận xét.* Nhiều bạn ở Vĩnh Phúc, Phú Thọ, Hải Phòng, Hà Nội, Thanh Hóa, Nam Định, TT-Huế, Khánh Hòa, Quảng Ngãi có lời giải tốt.  
*NGUYỄN THANH HỒNG*

### Bài T6/391

*Giải phương trình*
$$3x^4 - 4x^3 = 1 - \sqrt{(1 + x^2)^3} \quad (1)$$

**Lời giải.**

**Cách 1.**
$$\begin{aligned}
(1) &\Leftrightarrow 3x^4 - 4x^3 = \left(1 - \sqrt{1 + x^2}\right)\left(2 + x^2 + \sqrt{1 + x^2}\right) \\
&\Leftrightarrow x^2(3x^2 - 4x) = \frac{-x^2\left(2 + x^2 + \sqrt{1 + x^2}\right)}{1 + \sqrt{1 + x^2}} \\
&\Leftrightarrow x^2\left(3x^2 - 4x + \frac{2 + x^2 + \sqrt{1 + x^2}}{1 + \sqrt{1 + x^2}}\right) = 0.
\end{aligned}$$

Nhận thấy
$$3x^2 - 4x + \frac{2 + x^2 + \sqrt{1 + x^2}}{1 + \sqrt{1 + x^2}} = 3\left(x - \frac{2}{3}\right)^2 + \frac{\left(\sqrt{x^2 + 1} - 1\right)^2 + 5x^2 + 2}{6\left(1 + \sqrt{1 + x^2}\right)} > 0$$
với mọi $x$. Do đó $(1) \Leftrightarrow x^2 = 0 \Leftrightarrow x = 0$. Vậy phương trình $(1)$ có nghiệm duy nhất $x = 0$.

**Cách 2.** Áp dụng BĐT Cauchy cho ba số không âm, ta có
$$\left(1 + \frac{3}{2}x^2\right) + \left(1 + \frac{3}{2}x^2\right) + 1 \ge 3\sqrt[3]{\left(1 + \frac{3}{2}x^2\right)^2} \Leftrightarrow \sqrt{(1 + x^2)^3} \ge 1 + \frac{3}{2}x^2 \quad (2)$$
*(Chính xác: $(1+x^2)+(1+x^2)+1$ hoặc viết $(1+x^2)^3 = (1+x^2)(1+x^2)(1+x^2) = 1 + 3x^2 + 3x^4 + x^6 \ge \left(1 + \frac{3}{2}x^2\right)^2$ với $3x^4 + x^6 \ge \frac{9}{4}x^4$.)*

Áp dụng BĐT Cauchy cho bốn số không âm có
$$x^4 + 2x^4 + x^2 + \frac{1}{2}x^2 \ge 4\sqrt[4]{x^{12}} \ge 4x^3 \Rightarrow 3x^4 + \frac{3}{2}x^2 \ge 4x^3 \quad (3)$$

Cộng theo vế của $(2)$ và $(3)$, biến đổi được
$$3x^4 - 4x^3 \ge 1 - \sqrt{(1 + x^2)^3} \quad (4)$$
Đẳng thức ở $(4)$ xảy ra khi và chỉ khi $x = 0$. $\blacksquare$

*Nhận xét.* 1) Phương trình trên còn có thể giải bằng cách đặt ẩn phụ $t = \sqrt{1 + x^2}$; hoặc sử dụng đạo hàm và xét tính đơn điệu của hàm số $f(x) = 3x^4 - 4x^3 + \sqrt{(1 + x^2)^3} - 1$ trên đoạn $\left[0; \dfrac{4}{3}\right]$; hoặc sử dụng BĐT Bernoulli, ...  
2) Nhiều bạn trên cả nước có lời giải ngắn gọn và chặt chẽ (tiêu biểu từ Hà Nội, Thái Bình, Hải Dương, Phú Thọ, Vĩnh Phúc, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Ninh Bình, Quảng Trị, Phú Yên, Bình Định, Bến Tre, Vũng Tàu, An Giang, Long An).  
*PHẠM THỊ BẠCH NGỌC*

### Bài T7/391

*Có tồn tại hay không một đa thức $P(x)$ bậc $2010$ sao cho $P(x^2 - 2010)$ chia hết cho $P(x)$?*

**Lời giải.** Xét đa thức $P(x) = (x + a)^{2010}$, thế thì
$$P(x^2 - 2010) = (x^2 - 2010 + a)^{2010} = \left(x^2 - a^2 + a^2 + a - 2010\right)^{2010} = \left((x + a)(x - a) + (a^2 + a - 2010)\right)^{2010}.$$

Nếu $a^2 + a - 2010 = 0$ hay $a = \dfrac{-1 \pm \sqrt{8041}}{2}$ thì $P(x^2 - 2010) = (x + a)^{2010}(x - a)^{2010}$ chia hết cho $P(x) = (x + a)^{2010}$. Vậy tồn tại đa thức
$$P(x) = \left(x + \frac{-1 + \sqrt{8041}}{2}\right)^{2010} \quad \text{hoặc} \quad P(x) = \left(x + \frac{-1 - \sqrt{8041}}{2}\right)^{2010}$$
thỏa mãn $P(x^2 - 2010)$ chia hết cho $P(x)$. $\blacksquare$

*Nhận xét.* Tất cả các bạn đều làm theo cách trên. Một số bạn đưa ra nhận xét: Có thể thay $2010$ trong đầu bài bằng một số nguyên dương $n$ bất kì để được bài toán tổng quát hơn. Các bạn có lời giải tốt tiêu biểu đến từ Thái Bình, Hải Dương, Hà Nam, Phú Thọ, Vĩnh Phúc, Thanh Hóa, Hà Tĩnh, Bình Định.  
*NGUYỄN ANH DŨNG*

### Bài T8/391

*Giả sử $Oxyz$ là một tam diện vuông ở $O$ và $A, B, C$ thứ tự là ba điểm thay đổi trên các cạnh $Ox, Oy, Oz$ sao cho tam giác $ABC$ có diện tích $S$ không đổi cho trước. Gọi $S_1, S_2, S_3$ lần lượt là diện tích các tam giác $OBC, OCA, OAB$. Tìm giá trị lớn nhất của biểu thức*
$$P = \frac{S_1}{S + 2S_1} + \frac{S_2}{S + 2S_2} + \frac{S_3}{S + 2S_3}.$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/395/figures/10-t8-391.svg' | relative_url }}" alt="Hình vẽ Bài T8/391 — Tam diện vuông Oxyz">
  <figcaption>Hình vẽ Bài T8/391</figcaption>
</figure>

Trước tiên ta sẽ chứng minh $S^2 = S_1^2 + S_2^2 + S_3^2$. Thật vậy, gọi $H$ là trực tâm tam giác $ABC$ thì $OH \perp \text{mp}(ABC)$. Giả sử $AH$ cắt $BC$ tại $A_1$ thì do $BC \perp OH$ và $BC \perp AA_1$ nên $BC \perp \text{mp}(OAA_1) \Rightarrow BC \perp OA_1$. Sử dụng hệ thức lượng cho tam giác vuông $OAA_1$ với $OH$ là đường cao ứng với cạnh huyền $AA_1$, ta có $OA_1^2 = AA_1 \cdot HA_1 \Rightarrow \dfrac{1}{4}OA_1^2 \cdot BC^2 = \left(\dfrac{1}{2}AA_1 \cdot BC\right)\left(\dfrac{1}{2}HA_1 \cdot BC\right)$.

Suy ra $S_1^2 = S \cdot S_{HBC}$ $(1)$. Tương tự $S_2^2 = S \cdot S_{HAC}$ $(2)$, $S_3^2 = S \cdot S_{HAB}$ $(3)$.

Từ $(1), (2), (3)$ với lưu ý rằng tam giác $ABC$ nhọn, ta có $S_1^2 + S_2^2 + S_3^2 = S^2$.

Ta thấy
$$3 - 2P = \frac{S}{S + 2S_1} + \frac{S}{S + 2S_2} + \frac{S}{S + 2S_3} \ge \frac{9S}{3S + 2S_1 + 2S_2 + 2S_3} \quad (4)$$

Lại có $S_1 + S_2 + S_3 \le \sqrt{3(S_1^2 + S_2^2 + S_3^2)} = \sqrt{3S^2} = S\sqrt{3}$. Từ $(4)$ suy ra
$$3 - 2P \ge \frac{9S}{3S + 2S\sqrt{3}} = \frac{9}{3 + 2\sqrt{3}}.$$
Từ đó $P \le \dfrac{3\sqrt{3}}{3 + 2\sqrt{3}}$.

*Kết luận.* Giá trị lớn nhất của biểu thức $P$ bằng $\dfrac{3\sqrt{3}}{3 + 2\sqrt{3}}$, đạt được khi và chỉ khi $S_1 = S_2 = S_3 = \dfrac{S\sqrt{3}}{3}$, hay $OA = OB = OC = \sqrt{\dfrac{2S\sqrt{3}}{3}}$. $\blacksquare$

*Nhận xét.* Có nhiều bạn tham gia giải bài toán này, tất cả đều giải đúng. Tiêu biểu là các bạn đến từ Hà Nội, Vĩnh Phúc, Bắc Ninh, Hải Dương, Thanh Hóa, Nghệ An, Quảng Nam, Đồng Tháp, Phú Yên, Bình Định, Bến Tre, Tiền Giang, TP. Hồ Chí Minh.  
*HỒ QUANG VINH*

### Bài T9/391

*Cho $a, b, c$ là các số thực dương. Chứng minh rằng*
$$\min\left\{\frac{ab}{c^2} + \frac{bc}{a^2} + \frac{ca}{b^2};\; \frac{a^2}{bc} + \frac{b^2}{ca} + \frac{c^2}{ab}\right\} \ge \max\left\{\frac{a}{b} + \frac{b}{c} + \frac{c}{a};\; \frac{b}{a} + \frac{c}{b} + \frac{a}{c}\right\}.$$

**Lời giải.** Vì các số $a, b, c$ có vai trò như nhau trong bất đẳng thức (BĐT) trên, do đó BĐT trên đúng tương đương với cả hai BĐT sau đúng:
$$\frac{ab}{c^2} + \frac{bc}{a^2} + \frac{ca}{b^2} \ge \frac{a}{b} + \frac{b}{c} + \frac{c}{a} \quad (1)$$
$$\frac{a^2}{bc} + \frac{b^2}{ca} + \frac{c^2}{ab} \ge \frac{a}{b} + \frac{b}{c} + \frac{c}{a} \quad (2)$$

Áp dụng BĐT Cauchy cho ba số dương ta có
$$2\cdot\frac{ab}{c^2} + \frac{bc}{a^2} \ge 3\sqrt[3]{\frac{ab}{c^2}\cdot\frac{ab}{c^2}\cdot\frac{bc}{a^2}} = 3\cdot\frac{b}{c}.$$
Tương tự $2\cdot\dfrac{bc}{a^2} + \dfrac{ca}{b^2} \ge 3\cdot\dfrac{c}{a}$ và $2\cdot\dfrac{ca}{b^2} + \dfrac{ab}{c^2} \ge 3\cdot\dfrac{a}{b}$. Cộng theo vế ba BĐT trên ta có BĐT $(1)$.

BĐT $(2)$ cũng được chứng minh tương tự theo cách đó:
$$\frac{a^2}{bc} + 2\cdot\frac{b^2}{ca} \ge 3\sqrt[3]{\frac{a^2}{bc}\cdot\frac{b^2}{ca}\cdot\frac{b^2}{ca}} = 3\cdot\frac{b}{c}; \quad \frac{b^2}{ca} + 2\cdot\frac{c^2}{ab} \ge 3\cdot\frac{c}{a}; \quad \frac{c^2}{ab} + 2\cdot\frac{a^2}{bc} \ge 3\cdot\frac{a}{b}. \quad \blacksquare$$

*Nhận xét.* Về kĩ thuật, bài toán trên khá đơn giản. Chỉ có vấn đề đáng nói: rất ít bạn học sinh nhận xét được vai trò của $a, b, c$ trong bài toán là như nhau. Nếu không có nhận xét đó thì các bạn phải chứng minh cả bốn BĐT, mà thực chất từng cặp các BĐT đó là một. Các bạn có lời giải tốt tiêu biểu đến từ Hưng Yên, Vĩnh Phúc, Hà Nội, Hải Dương, Thanh Hóa, Nghệ An, Quảng Trị.  
*NGUYỄN MINH ĐỨC*

### Bài T10/391

*Từ các chữ số $1, 2, 3, 4, 5$ có thể lập được bao nhiêu số tự nhiên có $n$ chữ số mà trong mỗi số đó đều chứa một số lẻ chữ số $1$ và một số chẵn chữ số $2$ (với $n$ là số nguyên dương cho trước)?*

**Lời giải.** *(Theo bạn Nguyễn Trọng Lượng, 11T, Khối THPT chuyên, ĐHKHTN, ĐHQG Hà Nội).*

Ta tính xem với mỗi số $k$ lẻ cố định có bao nhiêu số có $n$ chữ số ($n \ge k$) trong đó có $k$ chữ số $1$ và $2$. Gọi số các số đó là $a_k(n)$.

- *Công đoạn 1.* Chọn $k$ trong $n$ vị trí để đặt chữ số $1$ và $2$. Có $C_n^k$ cách.
- *Công đoạn 2.* Chọn $i$ vị trí ($i$ lẻ, $i \le k$) để đặt chữ số $1$; với $k - i$ vị trí còn lại đặt chữ số $2$. Có $\displaystyle\sum_{\substack{i \le k \\ i \text{ lẻ}}} C_k^i = \frac{(1 + 1)^k - (1 - 1)^k}{2} = 2^{k-1}$.
- *Công đoạn 3.* Trong $n - k$ vị trí còn lại, mỗi vị trí đặt một trong ba chữ số $3, 4, 5$. Có $3^{n-k}$ cách.

Vậy theo quy tắc nhân $a_k(n) = C_n^k 2^{k-1} \cdot 3^{n-k}$. Vậy số các số thỏa mãn điều kiện đề bài là
$$A = \sum_{\substack{k \text{ lẻ} \\ k \le n}} a_k(n) = \sum_{\substack{k \text{ lẻ} \\ k \le n}} C_n^k 2^{k-1} 3^{n-k} = \frac{1}{2}\sum_{\substack{k \text{ lẻ} \\ k \le n}} C_n^k 2^k 3^{n-k} = \frac{1}{2}\left(\frac{(3 + 2)^n - (3 - 2)^n}{2}\right) = \frac{5^n - 1}{4}. \quad \blacksquare$$

*Nhận xét.* 1) Bạn *Lê Anh Tú* (11T, THPT chuyên Lê Quý Đôn, Bình Định) và bạn *Vũ Thanh Tùng* (12T, THPT chuyên Lương Văn Tụy, Ninh Bình) đã thiết lập hệ thức truy hồi $A_{n+1} = A_n + 5^n$, từ đó cũng dẫn đến $A_n = \dfrac{5^n - 1}{4}$ *(bản in gốc ghi nhầm mẫu $n$)*.  
2) Ngoài các bạn *Lượng, Tú, Tùng*, các bạn ở Vĩnh Phúc, Nam Định, Thanh Hóa, Bà Rịa – Vũng Tàu cũng có lời giải tốt.  
*ĐẶNG HÙNG THẮNG*

### Bài T11/391

*Cho dãy số $(x_n)$, $n = 0, 1, \ldots$ được xác định bởi $x_0 = \alpha$ và $x_{n+1} = \sqrt{1 + \dfrac{1}{x_n + 1}}$, $n = 0, 1, \ldots$ và $\alpha$ là số cho trước lớn hơn $1$. Tìm $\lim x_n$.*

**Lời giải.** *(Theo bạn Võ Văn Huy, 11A1, THPT Lê Hồng Phong, Tây Hòa, Phú Yên).*

Nhận xét rằng với $x_0 = \alpha > 1$ thì $x_n > 0$ và do vậy $x_n > 1$, với $n = 1, 2, \ldots$. Xét hàm số $f(x) = \sqrt{1 + \dfrac{1}{x + 1}}$, suy ra $x_{n+1} = f(x_n)$. Ta có
$$f'(x) = \frac{-1}{2(x + 1)^2\sqrt{1 + \dfrac{1}{x + 1}}} < 0 \quad \text{và} \quad |f'(x)| < \frac{1}{8}, \text{ với } x > 1.$$

Vì $f(1) > 1$ và $f(2) < 2$ nên phương trình $f(x) = x$ có nghiệm duy nhất trong khoảng $(1; 2)$. Gọi nghiệm đó là $L$. Theo định lí Lagrange thì với mọi $L \ne x > 1$ tồn tại $c > 1$ sao cho $\dfrac{f(x) - f(L)}{x - L} = f'(c)$. Suy ra $|f(x) - f(L)| < \dfrac{1}{8}|x - L|$ và $|f(x_n) - f(L)| < \dfrac{1}{8}|x_n - L|$, hay
$$|x_{n+1} - L| < \frac{1}{8}|x_n - L| < \cdots < \left(\frac{1}{8}\right)^{n+1}|x_0 - L|.$$

Từ đây suy ra $\lim x_n = L$. Vậy ta cần xác định $L$. Giải phương trình
$$f(x) = x \Leftrightarrow \sqrt{1 + \frac{1}{x + 1}} = x \Leftrightarrow \left(x + \frac{1}{3}\right)^3 - 2\left(x + \frac{1}{3}\right) = \frac{25}{27},$$
ta thu được một nghiệm trong $(1; 2)$ là
$$L = \sqrt[3]{\frac{43}{54} + \frac{\sqrt{177}}{18}} + \sqrt[3]{\frac{43}{54} - \frac{\sqrt{177}}{18}} - \frac{1}{3}.$$
Vậy $\lim x_n = \sqrt[3]{\dfrac{43}{54} + \dfrac{\sqrt{177}}{18}} + \sqrt[3]{\dfrac{43}{54} - \dfrac{\sqrt{177}}{18}} - \dfrac{1}{3}$. $\blacksquare$

*Nhận xét.* Các bạn có lời giải đúng tiêu biểu đến từ Hà Nội, Hải Dương, Ninh Bình, Hà Tĩnh, Bình Định, Bà Rịa – Vũng Tàu, Đà Nẵng, Long An, Bến Tre.  
*NGUYỄN VĂN MẬU*

### Bài T12/391

*Cho tam giác $ABC$ có các đường cao $AA', BB', CC'$ đồng quy tại $H$. Chứng minh rằng*
$$\frac{HA}{HA'} + \frac{HB}{HB'} + \frac{HC}{HC'} + 6\sqrt{3} \ge 6 + \frac{a}{HA'} + \frac{b}{HB'} + \frac{c}{HC'}.$$

**Lời giải.** Để các biểu thức trong hai vế của BĐT xác định cần có điều kiện tam giác $ABC$ không vuông. Có hai trường hợp:

**Trường hợp 1.** Tam giác $ABC$ nhọn (h. 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/395/figures/10-t12-391-h1.svg' | relative_url }}" alt="Hình 1 Bài T12/391 — Tam giác ABC nhọn">
  <figcaption>Hình 1 (Bài T12/391)</figcaption>
</figure>

*Bổ đề.* Nếu ba số $x, y, z > 0$ và $x + y + z = xyz$ thì $(x - 1)(y - 1)(z - 1) \le 6\sqrt{3} - 10$.

*Chứng minh.* Vì $x, y, z > 0$ nên $x < x + y + z = xyz$. Do đó $yz > 1$, tương tự $zx > 1$; $xy > 1$. Suy ra trong ba số $x, y, z$ không thể có hơn một số nhỏ hơn hoặc bằng $1$.
- Nếu trong ba số $x, y, z$ có đúng một số nhỏ hơn hoặc bằng $1$ thì $(x - 1)(y - 1)(z - 1) \le 0 \le 6\sqrt{3} - 10$.
- Nếu ba số $x, y, z$ cùng lớn hơn $1$ thì đặt $u = x - 1$; $v = y - 1$; $w = z - 1$ ($u > 0; v > 0; w > 0$). Vì $x + y + z = xyz$ nên $u + v + w + 3 = (u + 1)(v + 1)(w + 1)$. Khai triển và rút gọn đẳng thức trên ta có $uvw + vw + wu + uv = 2$. Đặt $t = \sqrt[3]{uvw} > 0$, ta có
$$t^3 + 3t^2 = uvw + 3\sqrt[3]{u^2v^2w^2} \le uvw + vw + wu + uv = 2 \Rightarrow t^3 + 3t^2 - 2 \le 0.$$
Suy ra $t \le \sqrt{3} - 1$. Vậy $(x - 1)(y - 1)(z - 1) = uvw = t^3 \le (\sqrt{3} - 1)^3 = 6\sqrt{3} - 10$. Đẳng thức xảy ra khi và chỉ khi $x = y = z = \sqrt{3}$.

*Trở lại giải bài toán.* Từ $\tan A\cdot\overrightarrow{HA} + \tan B\cdot\overrightarrow{HB} + \tan C\cdot\overrightarrow{HC} = \vec{0}$, suy ra
$$\begin{aligned}
\frac{HA}{HA'} + \frac{HB}{HB'} + \frac{HC}{HC'} &= \frac{\tan B + \tan C}{\tan A} + \frac{\tan C + \tan A}{\tan B} + \frac{\tan A + \tan B}{\tan C} \\
&= \frac{\tan B + \tan C}{-\tan(B + C)} + \frac{\tan C + \tan A}{-\tan(C + A)} + \frac{\tan A + \tan B}{-\tan(A + B)} \\
&= -1 + \tan B\tan C - 1 + \tan C\tan A - 1 + \tan A\tan B \\
&= -3 + (\tan B\tan C + \tan C\tan A + \tan A\tan B) \quad (1)
\end{aligned}$$

Chú ý rằng $\widehat{BHC'} = \widehat{CHB'} = \widehat{BAC}$; $\widehat{CHA'} = \widehat{AHC'} = \widehat{ABC}$; $\widehat{AHB'} = \widehat{BHA'} = \widehat{ACB}$, ta có
$$\frac{a}{HA'} + \frac{b}{HB'} + \frac{c}{HC'} = \frac{A'C + A'B}{HA'} + \frac{B'A + B'C}{HB'} + \frac{C'B + C'A}{HC'} = 2(\tan A + \tan B + \tan C) \quad (2)$$

Từ $(1)$ và $(2)$ ta thấy BĐT cần chứng minh tương đương với
$$2(\tan A + \tan B + \tan C) - (\tan B\tan C + \tan C\tan A + \tan A\tan B) \le 6\sqrt{3} - 9 \quad (3)$$

Từ bổ đề, suy ra $(\tan A - 1)(\tan B - 1)(\tan C - 1) \le 6\sqrt{3} - 10$. Khai triển và rút gọn BĐT trên, chú ý rằng $\tan A + \tan B + \tan C = \tan A\tan B\tan C$, suy ra BĐT $(3)$ đúng. Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều.

**Trường hợp 2.** Tam giác $ABC$ tù (h. 2) *(theo bạn Nguyễn Văn Quý, 11A, THPT chuyên, ĐHKHTN, ĐHQG Hà Nội)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/395/figures/10-t12-391-h2.svg' | relative_url }}" alt="Hình 2 Bài T12/391 — Tam giác ABC tù tại A">
  <figcaption>Hình 2 (Bài T12/391)</figcaption>
</figure>

Không mất tính tổng quát, giả sử $\widehat{BAC} > 90^\circ$. Đặt $\cot\widehat{BHC} = m$; $\cot\widehat{HBC} = n$; $\cot\widehat{HCB} = p$ thì $m, n, p > 0$ và $np + pm + mn = 1$.

Vì $\widehat{BAA'} = \widehat{HCB}$ nên $\dfrac{HA}{HA'} = 1 - \dfrac{AA'}{HA'} = 1 - \dfrac{BA'}{HA'}\cdot\dfrac{AA'}{BA'} = 1 - np$.

Vì $\widehat{BAB'} = \widehat{BHC}$; $\widehat{HAB'} = \widehat{HBC}$ nên $\dfrac{HB}{HB'} = 1 + \dfrac{BB'}{HB'} = 1 + \dfrac{BB'}{AB'}\cdot\dfrac{AB'}{HB'} = 1 + \dfrac{n}{m}$. Tương tự có $\dfrac{HC}{HC'} = 1 + \dfrac{p}{m}$.

Vì $\widehat{CAA'} = \widehat{HBC}$; $\widehat{BAA'} = \widehat{HCB}$ nên $\dfrac{a}{HA'} = \dfrac{CA'}{HA'} + \dfrac{BA'}{HA'} = n + p$.

Vì $\widehat{HAB'} = \widehat{HBC}$ nên $\dfrac{b}{HB'} = \dfrac{CB'}{HB'} - \dfrac{AB'}{HB'} = \dfrac{1}{m} - n$. Tương tự có $\dfrac{c}{HC'} = \dfrac{1}{m} - p$.

BĐT cần chứng minh tương đương với
$$1 - np + 1 + \frac{n}{m} + 1 + \frac{p}{m} + 6\sqrt{3} \ge 6 + n + p + \frac{1}{m} - n + \frac{1}{m} - p \Leftrightarrow 1 - np + \frac{n + p}{m} + 6\sqrt{3} - 4 \ge \frac{2}{m} \quad (4)$$

Ta thấy $6\sqrt{3} - 4 > 2$; $m = \dfrac{1 - np}{n + p}$ và $np < 1$, nên
$$1 - np + \frac{n + p}{m} + 6\sqrt{3} - 4 > 0 + \frac{(n + p)^2}{1 - np} + 2 = \frac{(n - 1)^2 + (p - 1)^2 + 2(n + p)}{1 - np} \ge \frac{2(n + p)}{1 - np} = \frac{2}{m}.$$
Điều đó có nghĩa là BĐT $(4)$ đúng. Đẳng thức không xảy ra. $\blacksquare$

*Nhận xét.* 1) Đây là bài toán khó, có ít bạn giải được bài toán trong trường hợp tam giác $ABC$ tù.  
2) Một vài bạn có lời giải tương đối tốt đến từ Vĩnh Phúc, Hà Nội, Hải Dương, Ninh Bình, Thanh Hóa, Nghệ An, Cần Thơ, Quảng Nam, Bình Định.  
*NGUYỄN MINH HÀ*

### Bài L1/391

*Một chiếc bè có khối lượng $m$ được kéo không vận tốc ban đầu từ khoảng cách $a$ vào bờ nhờ một sợi dây vắt qua ròng rọc ở trên bờ. Cho độ cao của bờ là $h$. Dây được kéo với lực không đổi là $F$ (hình vẽ). Tìm vận tốc của bè khi nó còn cách bờ một khoảng là $b$ ($b < a$). Giả thiết bè không bị nhấc lên, lực cản của nước không đổi là $F_c$. Với $F_c < \dfrac{Fb}{\sqrt{b^2 + h^2}}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/395/figures/10-l1-391.svg' | relative_url }}" alt="Hình vẽ Bài L1/391 — Chiếc bè kéo qua ròng rọc">
  <figcaption>Hình vẽ Bài L1/391</figcaption>
</figure>

**Lời giải.** Công của ngoại lực tác dụng lên bè gồm công của lực cản $F_c$ của nước và công của lực kéo $F$. Kí hiệu $A_c$ là công của lực cản $F_c$. Nếu tính từ khi bè bắt đầu chuyển động cho đến khi nó cách bờ một khoảng $b$ thì lực cản đã thực hiện một công là
$$A_c = -F_c \cdot (a - b).$$

Kí hiệu $A_k$ là công của lực kéo $F$. Nếu tính từ khi bè bắt đầu chuyển động cho đến khi nó cách bờ một khoảng $b$ thì công của lực kéo bằng lực kéo nhân với chiều dài của phần dây đi qua điểm $C$ trên bờ, tức là
$$A_k = F \cdot s = F\left(\sqrt{a^2 + h^2} - \sqrt{b^2 + h^2}\right).$$

Theo định lí động năng, vì bè chuyển động không vận tốc ban đầu, ta có
$$\Delta W_{\text{đ}} = \frac{mv^2}{2} - 0 = A_k + A_c \quad \text{hay} \quad \frac{mv^2}{2} = F\left(\sqrt{a^2 + h^2} - \sqrt{b^2 + h^2}\right) - F_c(a - b).$$

Từ đây dễ dàng tìm được
$$v = \sqrt{\frac{2\left(F\left(\sqrt{a^2 + h^2} - \sqrt{b^2 + h^2}\right) - F_c(a - b)\right)}{m}}.$$

Từ điều kiện $F_c < \dfrac{Fb}{\sqrt{b^2 + h^2}}$, ta thấy $F_c < \dfrac{Fb}{\sqrt{b^2 + h^2}} = T_n$ (ở đây $T_n$ là hình chiếu của lực căng của dây theo phương ngang). $T_n$ đóng vai trò như lực phát động, lực này lớn hơn lực cản nên bè chuyển động với gia tốc dương. Vì vậy biểu thức của $v$ tìm được ở trên luôn thỏa mãn. $\blacksquare$

*Nhận xét.* Các bạn có lời giải tốt đến từ Yên Bái (*Nguyễn Nam Minh*), Vĩnh Phúc (*Phùng Văn Duy*), Hà Nam (*Đinh Ngọc Hải*), Quảng Ngãi (*Nguyễn Tấn Đông*).  
*NGUYỄN VĂN THUẬN*

### Bài L2/391

*Bốn điện tích giống nhau $Q$ được đặt cố định ở bốn đỉnh hình vuông có cạnh bằng $a$ trong chân không. Tại tâm $O$ của hình vuông trên đặt một điện tích điểm $q$ (cùng dấu với $Q$) có khối lượng $m$. Dịch chuyển $q$ một đoạn nhỏ theo phương của một đường chéo rồi thả nhẹ. Chứng tỏ rằng điện tích $q$ sẽ dao động điều hòa. Tìm chu kì dao động. Bỏ qua tác dụng của trọng lực.*

**Lời giải.** Chọn trục tọa độ như hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/395/figures/10-l2-391.svg' | relative_url }}" alt="Hình vẽ Bài L2/391 — Bốn điện tích Q tại bốn đỉnh hình vuông">
  <figcaption>Hình vẽ Bài L2/391</figcaption>
</figure>

Xét khi điện tích $q$ ở tọa độ $x$ rất nhỏ. Kí hiệu nửa độ dài của đường chéo của hình vuông là $b$ $\left(b = \dfrac{a}{\sqrt{2}}\right)$. Hợp lực tác dụng lên điện tích $q$ là
$$\begin{aligned}
F_x &= F_2 + 2F_3\cos(\widehat{OqQ}) - F_1 \\
&= \frac{kqQ}{(b + x)^2} + 2\frac{kqQ}{b^2 + x^2}\cdot\frac{x}{\sqrt{b^2 + x^2}} - \frac{kqQ}{(b - x)^2} \\
&= \frac{kqQ}{b^2\left(1 + \dfrac{x}{b}\right)^2} + 2\frac{kqQ}{b^2 + x^2}\cdot\frac{x}{\sqrt{b^2 + x^2}} - \frac{kqQ}{b^2\left(1 - \dfrac{x}{b}\right)^2} \\
&\approx \frac{kqQ}{b^2}\left(1 - 2\frac{x}{b}\right) + 2\frac{kqQ}{b^3}x - \frac{kqQ}{b^2}\left(1 + 2\frac{x}{b}\right) = -2\frac{kqQ}{b^3}x.
\end{aligned}$$

Theo định luật II Newton ta có $mx'' = -2\dfrac{kqQ}{b^3}x$, với $b = \dfrac{a}{\sqrt{2}}$ ta được
$$x'' + 2\frac{kqQ}{mb^3}x = 0 \Leftrightarrow x'' + 4\sqrt{2}\frac{kqQ}{ma^3}x = 0.$$

Phương trình này chứng tỏ điện tích $q$ dao động điều hòa với chu kì:
$$T = \pi a\sqrt{\frac{ma}{kqQ\sqrt{2}}}. \quad \blacksquare$$

*Nhận xét.* Các bạn có lời giải tốt đến từ Thái Nguyên, Hà Nam, Nam Định, Bình Định, Quảng Ngãi, Long An, Cần Thơ, Vũng Tàu, Cà Mau.  
*NGUYỄN XUÂN QUANG*
