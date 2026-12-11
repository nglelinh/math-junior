---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 315)"
slug: "12-giai-bai-ky-truoc-315"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 319
month: "01"
year: 2004
magazine_pages: "16–23"
pages: "16–23"
lang: vi
permalink: /thtt/319/12-giai-bai-ky-truoc-315/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/319/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/315 (Lớp 6)

*Gọi $A$ là tích các số nguyên liên tiếp từ $1$ đến $1001$ và $B$ là tích các số nguyên liên tiếp từ $1002$ đến $2002$. Hỏi số $A + B$ có chia hết cho $2003$ không? Bạn tìm được mấy cách giải?*

**Lời giải.**

*Cách 1.* Ta có $A = 1\cdot 2\cdots 1001$ và $B = 1002\cdot 1003\cdots 2002$. Ta viết:
$$B = (2003 - 1001)(2003 - 1000)\cdots(2003 - 1).$$
Nếu thực hiện các phép toán để khai triển $B$ thì ta được một tổng mà trong đó, ngoài số hạng $-1001\cdot 1000\cdots 2\cdot 1$, tất cả các số hạng còn lại đều chứa thừa số $2003$.

Như vậy $B = 2003n - 1001\cdot 1000\cdots 2\cdot 1 = 2003n - A$ với $n$ là một số tự nhiên. Từ đó, ta được $A + B = 2003n$ là một số chia hết cho $2003$.

*Cách 2.* Ta có các cặp số nguyên sau đây có cùng số dư khi chia cho $2003$: $1002$ và $-1001$, $1003$ và $-1000$, ..., $2002$ và $-1$. Do đó tích $B = 1002\cdot 1003\cdots 2002$ và tích $-A = -1001\cdot 1000\cdots 2\cdot 1$ có cùng số dư khi chia cho $2003$ nên $A + B = B - (-A)$ chia hết cho $2003$.

*Nhận xét.* Một số bạn đã đưa ra bài toán tổng quát sau: Nếu $a$ và $a_1, a_2, \dots, a_n$ là các số nguyên và $n$ là số tự nhiên lẻ thì $a_1 a_2 \cdots a_n + (a - a_1)(a - a_2)\cdots(a - a_n) \mathrel{\vdots} a$. Các bạn có lời giải tốt đến từ Hà Nội, Hà Tây, Hải Dương, Khánh Hòa.  
*Nguyễn Anh Dũng*

### Bài T2/315 (Lớp 7)

*Chứng minh rằng tổng*
$$A = \frac{1}{3^2} - \frac{1}{3^4} + \dots + \frac{1}{3^{4n-2}} - \frac{1}{3^{4n}} + \dots + \frac{1}{3^{98}} - \frac{1}{3^{100}}$$
*nhỏ hơn $0{,}1$. Hãy tổng quát hóa bài toán trên.*

**Lời giải.** Ta có:
$$9A = 1 - \frac{1}{3^2} + \frac{1}{3^4} - \dots + \frac{1}{3^{4n-4}} - \frac{1}{3^{4n-2}} + \dots + \frac{1}{3^{96}} - \frac{1}{3^{98}}$$
$$\Rightarrow 9A = 1 - \left(\frac{1}{3^2} - \frac{1}{3^4} + \dots - \frac{1}{3^{4n-4}} + \frac{1}{3^{4n-2}} - \dots - \frac{1}{3^{96}} + \frac{1}{3^{98}} - \frac{1}{3^{100}}\right) - \frac{1}{3^{100}}$$
$$\Rightarrow 9A = 1 - A - \frac{1}{3^{100}} \Rightarrow 10A = 1 - \frac{1}{3^{100}} < 1 \Rightarrow A < \frac{1}{10} = 0{,}1.$$

*Bài toán tổng quát:* Chứng minh rằng tổng
$$B = \frac{1}{a^2} - \frac{1}{a^4} + \dots + \frac{1}{a^{4n-2}} - \frac{1}{a^{4n}}$$
nhỏ hơn $\dfrac{1}{a^2 + 1}$, trong đó $n \in \mathbb{N}^*$. Chứng minh tương tự như trên.

*Nhận xét.* Nhiều bạn ở Phú Thọ, Vĩnh Phúc, Hà Tây, Bắc Ninh, Hải Dương, Quảng Nam, Bình Định có lời giải đúng, gọn.  
*Việt Hải*

### Bài T3/315

*Tìm giá trị lớn nhất của tổng $T = \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}$, trong đó $a, b, c$ là các số nguyên dương thỏa mãn $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} < 1$.*

**Lời giải.** *(Của bạn Nguyễn Thị Hoàng Oanh, $9^1$, THCS Đinh Tiên Hoàng, Ninh Hòa, Khánh Hòa).*

Do vai trò của $a, b, c$ bình đẳng, ta giả sử $a \le b \le c$. Vì $a, b, c \in \mathbb{Z}^+$ và $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} < 1$ $(*)$ nên $2 \le a \le b \le c$. Xét các trường hợp:

1) $a = 2$, thì từ $(*)$ suy ra $b \ge 3$.
   - Nếu $b = 3$ thì $T = \dfrac{1}{2} + \dfrac{1}{3} + \dfrac{1}{c} < 1 \iff c > 6$. Để $T$ đạt giá trị lớn nhất thì $c = 7$. Khi đó $T = \dfrac{1}{2} + \dfrac{1}{3} + \dfrac{1}{7} = \dfrac{41}{42}$.
   - Nếu $b \ge 4$ thì do $(*)$ ta có $c \ge 5$. Khi đó $T \le \dfrac{1}{2} + \dfrac{1}{4} + \dfrac{1}{5} = \dfrac{19}{20} < \dfrac{41}{42}$.
2) $a \ge 3$, thì $b \ge 3$ và do $(*)$ ta có $c \ge 4$. Khi đó $T \le \dfrac{1}{3} + \dfrac{1}{3} + \dfrac{1}{4} = \dfrac{11}{12} < \dfrac{41}{42}$.

Vậy giá trị lớn nhất của $T$ đạt được là $\dfrac{41}{42}$ khi $(a, b, c) = (2, 3, 7)$ và các hoán vị của nó.

*Nhận xét.* Nhiều bạn đưa ra kết quả sai do xét thiếu một số trường hợp. Ngoài bạn Oanh có các bạn ở Bắc Ninh, Hải Dương, Vĩnh Phúc, Thanh Hóa, Bắc Giang giải chặt chẽ.  
*Trần Hữu Nam*

### Bài T4/315

*Giải phương trình*
$$\sqrt{\frac{42}{5 - x}} + \sqrt{\frac{60}{7 - x}} = 6. \qquad (1)$$

**Lời giải.** *(Của bạn Nguyễn Kim Thuật, 9A, THCS Yên Lạc, Vĩnh Phúc).*

ĐK để PT $(1)$ có nghĩa là $x < 5$.
$$(1) \iff \left(3 - \sqrt{\frac{42}{5 - x}}\right) + \left(3 - \sqrt{\frac{60}{7 - x}}\right) = 0 \iff \frac{9 - \dfrac{42}{5 - x}}{3 + \sqrt{\dfrac{42}{5 - x}}} + \frac{9 - \dfrac{60}{7 - x}}{3 + \sqrt{\dfrac{60}{7 - x}}} = 0.$$
Rút gọn tử thức của hai phân thức trên được $3(1 - 3x)\cdot A = 0$, trong đó biểu thức $A > 0$, suy ra PT này có nghiệm duy nhất $x = \dfrac{1}{3}$. Thử lại đúng.

*Nhận xét.* Khá đông bạn giải đúng; một số bạn chứng minh hàm số vế trái đồng biến trên $(-\infty, 5)$ nên có nghiệm duy nhất $x = 1/3$. Ngoài bạn Thuật có nhiều bạn ở Bắc Giang, Bắc Ninh, Hà Nội, Hà Tây, Hà Tĩnh, Hải Dương, Hưng Yên, Khánh Hòa, Nghệ An, Phú Thọ, Thanh Hóa, Tiền Giang, Vĩnh Long, Vĩnh Phúc có lời giải ngắn gọn.  
*Vũ Đình Hòa*

### Bài T5/315

*Tìm giá trị lớn nhất của biểu thức $xy + yz + zx$ trong đó $x, y, z$ là các số thực dương thỏa mãn các điều kiện: $x \ge y \ge z$ và $32 - 3x^2 = z^2 = 16 - 4y^2$.*

**Lời giải.** *(Dựa theo bạn Nguyễn Kim Thuật, 9A, THCS Yên Lạc, Vĩnh Phúc).*

Từ giả thiết của đề bài ta có: $y^2 = \dfrac{16 - z^2}{4}$; $x^2 = \dfrac{32 - z^2}{3}$. Vì $y \ge z$ nên $\dfrac{16 - z^2}{4} \ge z^2 \Rightarrow 5z^2 \le 16$ hay $z \le \dfrac{4}{\sqrt{5}}$ $(1)$.

Mặt khác: $x^2 - 3y^2 = \dfrac{32 - z^2}{3} - \dfrac{48 - 3z^2}{4} = \dfrac{5z^2 - 16}{12} \le 0$ (theo $(1)$) suy ra $x \le y\sqrt{3}$ $(2)$.

Từ đó $xy \le \sqrt{3}y^2$;
$$xz = \sqrt{3}\left(\frac{x}{\sqrt{3}}\cdot z\right) \le \frac{\sqrt{3}}{2}\left(\frac{x^2}{3} + z^2\right) \le \frac{\sqrt{3}}{2}(y^2 + z^2); \qquad yz \le \frac{1}{2}(y^2 + z^2).$$
Suy ra:
$$xy + yz + zx \le \sqrt{3}y^2 + \frac{\sqrt{3}}{2}(y^2 + z^2) + \frac{1}{2}(y^2 + z^2) = \left(\sqrt{3} + \frac{\sqrt{3}}{2} + \frac{1}{2}\right)\left(\frac{16 - z^2}{4}\right) + \left(\frac{\sqrt{3} + 1}{2}\right)z^2$$
$$= 2(3\sqrt{3} + 1) + \left(\frac{3 + \sqrt{3}}{8}\right)z^2 \le (6\sqrt{3} + 2) + \left(\frac{3 + \sqrt{3}}{8}\right)\cdot\frac{16}{5} = \frac{32\sqrt{3} + 16}{5}.$$

Dấu đẳng thức xảy ra khi và chỉ khi $x = 4\sqrt{\dfrac{3}{5}}, y = z = \dfrac{4}{\sqrt{5}}$.

Tóm lại giá trị lớn nhất của biểu thức $xy + yz + zx$ là $\dfrac{32\sqrt{3} + 16}{5}$, đạt được khi và chỉ khi $(x, y, z) = \left(4\sqrt{\dfrac{3}{5}}, \dfrac{4}{\sqrt{5}}, \dfrac{4}{\sqrt{5}}\right)$.

*Nhận xét.* Một số bạn tìm được $\max(xy + yz + zx) = 16$ tại $(2\sqrt{2}, \sqrt{2}, 2\sqrt{2})$ nhưng bộ này không thỏa mãn $x \ge y \ge z$. Ngoài bạn Thuật có nhiều bạn ở Bắc Giang, Vĩnh Phúc, Hải Dương, Thanh Hóa, Nghệ An có lời giải tốt.  
*Hồ Quang Vinh*

### Bài T6/315

*Cho góc $\widehat{xAy} = 90^\circ$ và một điểm $M$ nào đó nằm bên trong góc $xAy$. Gọi $H, K$ lần lượt là hình chiếu của $M$ trên $Ax, Ay$. Trên đường thẳng qua $M$ vuông góc với $HK$ lấy điểm $P$ thỏa mãn $PM = HK$. Tìm quỹ tích điểm $P$ khi $M$ thay đổi bên trong góc $xAy$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/319/figures/giai-t6-315.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T6/315">
</figure>

**Lời giải.**

*1. Phần thuận.*
- a) Trường hợp $M$ và $P$ nằm cùng phía đối với đường thẳng $HK$. Khi đó $P$ nằm trong góc $xAy$. Từ $P$ hạ $PE \perp Ax$, $PF \perp Ay$ ($E \in Ax, F \in Ay$), $HM$ kéo dài cắt $PF$ tại $I$. Hai tam giác vuông $MIP$ và $KMH$ có $HK = PM$ (gt), $\widehat{HKM} = \widehat{PMI}$ (góc có cạnh tương ứng vuông góc) $\Rightarrow \triangle MIP = \triangle KMH \Rightarrow MI = KM = FI$ và $IP = MH = KA \Rightarrow PF = AF$ hay $PF = PE \Rightarrow P$ thuộc tia phân giác $At$ của góc $xAy$.
- b) Trường hợp $M$ và $P$ nằm khác phía đối với $HK$. Bằng cách lấy $P_1$ đối xứng với $P$ qua $M$ ta có $\triangle APP_1$ vuông tại $A$ (do $MP = MP_1 = MA$), suy ra $P$ thuộc đường thẳng $\Delta$ vuông góc với tia phân giác $At$ của góc $xAy$ tại $A$.

*2. Phần đảo.* Lấy $P'$ thuộc tia phân giác của góc $xAy$ (trường hợp $P' \in \Delta$ bạn đọc tự làm). Hạ $P'E' \perp Ax$, $P'F' \perp Ay$. Lấy $M'$ thuộc $E'F'$. Gọi $H'$ và $K'$ lần lượt là hình chiếu của $M'$ trên $Ax, Ay$. Đường thẳng $P'M'$ cắt $H'K'$ tại $J'$. Ta phải chứng minh $M'P' \perp H'K'$ và $M'P' = H'K'$. Thật vậy, ta có $AE'P'F'$ là hình vuông $\Rightarrow M'P' = M'A = H'K'$. Mặt khác, $\triangle M'I'P' = \triangle K'M'H' \Rightarrow \widehat{H'K'M'} = \widehat{P'M'I'} = \widehat{H'M'J'} \Rightarrow M'J' \perp H'K'$.

*3. Kết luận.* Quỹ tích các điểm $P$ khi $M$ thay đổi trong góc $xAy$ là tia phân giác $At$ của góc $xAy$ và đường thẳng $\Delta$ vuông góc với tia $At$ tại $A$.

*Nhận xét.* Nhiều bạn xét thiếu trường hợp nên kết luận quỹ tích không đầy đủ. Các bạn có lời giải tốt đến từ Vĩnh Phúc, Nam Định, Hải Dương, Hưng Yên, Thanh Hóa, Nghệ An, Khánh Hòa.  
*Nguyễn Xuân Bình*

### Bài T7/315

*Cho tam giác $ABC$ có ba góc nhọn, nội tiếp trong đường tròn tâm $O$ bán kính $R$. Gọi $D, E, F$ lần lượt là giao điểm của các đường thẳng $AO$ với $BC$, $BO$ với $AC$, $CO$ với $AB$. Chứng minh rằng: $AD + BE + CF \ge \dfrac{9R}{2}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/319/figures/giai-t7-315.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T7/315">
</figure>

**Lời giải.** Kí hiệu $S$ là diện tích. Ta có:
$$\frac{OA}{AD} = \frac{S_{AOC}}{S_{ADC}} = \frac{S_{AOB}}{S_{ABD}} = \frac{S_{AOB} + S_{AOC}}{S_{ABC}}.$$
Tương tự:
$$\frac{OB}{BE} = \frac{S_{OAB} + S_{OBC}}{S_{ABC}}, \qquad \frac{OC}{CF} = \frac{S_{OAC} + S_{OBC}}{S_{ABC}}.$$
Suy ra $\dfrac{OA}{AD} + \dfrac{OB}{BE} + \dfrac{OC}{CF} = 2$ hay $R\left(\dfrac{1}{AD} + \dfrac{1}{BE} + \dfrac{1}{CF}\right) = 2$.

Từ đó áp dụng BĐT Bu-nhi-a-cốp-xki ta được:
$$2(AD + BE + CF) = R(AD + BE + CF)\left(\frac{1}{AD} + \frac{1}{BE} + \frac{1}{CF}\right) \ge 9R.$$
Vậy $AD + BE + CF \ge \dfrac{9R}{2}$. Dấu đẳng thức xảy ra khi và chỉ khi $\triangle ABC$ đều.

*Nhận xét.* Nhiều bạn ở Vĩnh Phúc, Hải Dương, Hà Nam, Nam Định, Thanh Hóa, Hà Tĩnh, Khánh Hòa, Tp. Hồ Chí Minh có lời giải tốt.  
*Vũ Kim Thủy*

### Bài T8/315

*Tìm tất cả các số tự nhiên $a$ sao cho tồn tại số tự nhiên $n > 1$ mà $a^n + 1$ chia hết cho $n^2$.*

**Lời giải.** *(Của bạn Nguyễn Triều Dương, 12A1, THPT ch. Vĩnh Phúc, Vĩnh Phúc).*

Giả sử tìm được $a \in \mathbb{N}$ sao cho $\exists n \in \mathbb{N}, n > 1$ và $(a^n + 1) \mathrel{\vdots} n^2$. Trước hết $n$ lẻ. Thật vậy nếu $n$ chẵn thì $n^2 \equiv 0 \pmod 4$, mâu thuẫn với $a^n + 1$ đồng dư với $1$ hoặc $2 \pmod 4$ (do $a^n$ là số chính phương).

Gọi $p$ là ước nguyên tố bé nhất của $n$ ($p$ lẻ). Ta có $a^n \equiv -1 \pmod p \iff (-a)^n \equiv 1 \pmod p$ $(*)$. Gọi $h$ là cấp của $(-a) \pmod p$, nghĩa là số mũ $n$ bé nhất thỏa mãn $(*)$. Theo tính chất cơ bản của cấp thì $h \mid (p - 1)$ và $h \mid n$.

Nếu $h \ge 2$ thì $h$ có ước nguyên tố $q$. Khi đó $q \mid n$ và $q \le h \le p - 1 < p$. Điều này trái với giả thiết $p$ là ước nguyên tố bé nhất của $n$. Thành thử $h = 1$ hay $(a + 1) \mathrel{\vdots} p$.

Vậy $a + 1$ phải có ước nguyên tố lẻ.

Ngược lại giả sử $a + 1$ có ước nguyên tố lẻ $p$. Ta chứng minh $(a^p + 1) \mathrel{\vdots} p^2$. Thật vậy $a^p + 1 = (a + 1)(a^{p-1} - a^{p-2} + \dots - a + 1)$. Vì $a \equiv -1 \pmod p$ và $p$ lẻ nên $a^{p-1} - a^{p-2} + \dots - a + 1 \equiv p \equiv 0 \pmod p$. Do đó $(a^p + 1) \mathrel{\vdots} p^2$.

*Kết luận:* Các số $a \in \mathbb{N}^*$ cần tìm là các số $a$ mà $a + 1$ có ước lẻ. Nói cách khác $a \ne 2^k - 1$.

*Nhận xét.* Đa số các bạn tham gia giải bài này giải đúng. Các bạn có lời giải tốt đến từ Tp. HCM, Hải Dương, Đà Nẵng, Vĩnh Phúc, Hà Nội, Nghệ An, Phú Thọ, Bắc Giang.  
*Đặng Hùng Thắng*

### Bài T9/315

*Chứng minh bất đẳng thức*
$$\frac{\sin^{n+2} x}{\cos^n x} + \frac{\cos^{n+2} x}{\sin^n x} \ge 1$$
*trong đó $0 < x < \dfrac{\pi}{2}$ và $n$ là số nguyên dương.*

**Lời giải.** Vì $0 < x < \dfrac{\pi}{2}$ nên ta có
$$(\sin^{2n} x - \cos^{2n} x)(\sin^2 x - \cos^2 x) \ge 0 \quad \text{hay} \quad (\tan^n x - \cot^n x)(\sin^2 x - \cos^2 x) \ge 0$$
$$\iff \tan^n x \sin^2 x + \cot^n x \cos^2 x \ge \cot^n x \sin^2 x + \tan^n x \cos^2 x.$$
Suy ra:
$$\frac{\sin^{n+2} x}{\cos^n x} + \frac{\cos^{n+2} x}{\sin^n x} \ge \frac{1}{2}(\tan^n x + \cot^n x)(\sin^2 x + \cos^2 x) \ge 1$$
(vì $\tan^n x + \cot^n x \ge 2$, theo BĐT Cô-si).

Vậy $\dfrac{\sin^{n+2} x}{\cos^n x} + \dfrac{\cos^{n+2} x}{\sin^n x} \ge 1$. Dấu đẳng thức xảy ra khi và chỉ khi $\sin^2 x = \cos^2 x$ với $0 < x < \dfrac{\pi}{2}$ hay $x = \dfrac{\pi}{4}$.

*Nhận xét.* Đây là một đề toán quen thuộc và dễ. Có hơn $300$ bài giải gửi đến tòa soạn, đa số làm theo cách trên.  
*Nguyễn Văn Mậu*

### Bài T10/315

*Các dãy số $(u_n)$ và $(v_n)$ ($n = 0, 1, 2, \dots$) được xác định bởi:*
$$u_0 = 2001, \ u_1 = 2002, \ v_0 = v_1 = 1,$$
$$u_{n+2} = \sqrt[2002]{\frac{u_n}{v_{n+1}^{2001}}}, \quad v_{n+2} = \sqrt[2002]{\frac{v_n}{u_{n+1}^{2001}}} \quad \text{với mọi } n = 0, 1, 2, \dots$$
*Chứng minh rằng tồn tại các giới hạn sau và tìm các giới hạn đó:*
$$\lim_{n \to +\infty} u_{2n}, \quad \lim_{n \to +\infty} u_{2n+1}, \quad \lim_{n \to +\infty} v_{2n}, \quad \lim_{n \to +\infty} v_{2n+1}.$$

**Lời giải.** Nhận xét $u_n > 0, v_n > 0$ với mọi $n = 0, 1, 2, \dots$ Để đơn giản, chúng ta kí hiệu $\alpha = 2002$, $\alpha \in \mathbb{R}, \alpha > 1$.

Đặt $x_n = \ln u_n - \ln v_n$, $n = 0, 1, 2, \dots$ Ta có:
$$\frac{u_{n+2}}{v_{n+2}} = \sqrt[\alpha]{\frac{u_n}{v_n}\cdot\left(\frac{u_{n+1}}{v_{n+1}}\right)^{\alpha - 1}} \Rightarrow \ln\left(\frac{u_{n+2}}{v_{n+2}}\right) = \frac{1}{\alpha}\ln\left(\frac{u_n}{v_n}\right) + \frac{\alpha - 1}{\alpha}\ln\left(\frac{u_{n+1}}{v_{n+1}}\right),$$
tức là $x_{n+2} = \dfrac{\alpha - 1}{\alpha}x_{n+1} + \dfrac{1}{\alpha}x_n$ với mọi $n = 0, 1, 2, \dots$

Chú ý $x_0 = \ln(\alpha - 1)$, $x_1 = \ln\alpha$. Chứng minh bằng quy nạp theo $n = 0, 1, 2, \dots$ ta có:
$$x_n = A + B\cdot\left(-\frac{1}{\alpha}\right)^n, \qquad (1)$$
trong đó $A = \dfrac{1}{\alpha + 1}\ln\bigl((\alpha - 1)\cdot \alpha^\alpha\bigr)$, $B = \dfrac{\alpha}{\alpha + 1}\ln\left(\dfrac{\alpha - 1}{\alpha}\right)$. (Chúng ta dùng phương trình đặc trưng của dãy số $(x_n)$ để tìm ra công thức trên).

Tương tự, đặt $y_n = \ln u_n + \ln v_n$, $n = 0, 1, 2, \dots$ Ta có:
$$u_{n+2}\cdot v_{n+2} = \sqrt[\alpha]{\frac{u_n \cdot v_n}{(u_{n+1}\cdot v_{n+1})^{\alpha - 1}}} \Rightarrow y_{n+2} = \frac{1}{\alpha}y_n - \frac{\alpha - 1}{\alpha}y_{n+1} \quad \forall n = 0, 1, 2, \dots$$
Chú ý $y_0 = \ln(\alpha - 1)$, $y_1 = \ln\alpha$. Chứng minh bằng quy nạp theo $n = 0, 1, 2, \dots$ ta có:
$$y_n = C(-1)^n + D\cdot\frac{1}{\alpha^n}, \qquad (2)$$
trong đó $C = \dfrac{1}{\alpha + 1}\ln\left(\dfrac{\alpha - 1}{\alpha^\alpha}\right)$, $D = \dfrac{1}{\alpha + 1}\ln\bigl(\alpha(\alpha - 1)\bigr)$.

Từ $(1)$ và $(2)$ ta suy ra $\lim\limits_{n \to +\infty}(\ln u_n - \ln v_n) = A$, $\lim\limits_{n \to +\infty}(\ln u_{2n} + \ln v_{2n}) = C$ và $\lim\limits_{n \to +\infty}(\ln u_{2n+1} + \ln v_{2n+1}) = -C$.

Do đó:
$$\lim_{n \to +\infty}\ln u_{2n} = \frac{A + C}{2} = \frac{1}{2(\alpha + 1)}\left(\ln\bigl((\alpha - 1)\alpha^\alpha\bigr) + \ln\left(\frac{\alpha - 1}{\alpha^\alpha}\right)\right) = \frac{1}{\alpha + 1}\ln(\alpha - 1) = \ln\sqrt[2003]{2001},$$
$$\lim_{n \to +\infty}\ln u_{2n+1} = \frac{A - C}{2} = \frac{1}{\alpha + 1}\ln(\alpha^\alpha) = \ln\sqrt[2003]{2002^{2002}},$$
$$\lim_{n \to +\infty}\ln v_{2n} = \frac{C - A}{2} = \ln\left(\frac{1}{\sqrt[2003]{2002^{2002}}}\right), \qquad \lim_{n \to +\infty}\ln v_{2n+1} = \frac{-C - A}{2} = \ln\left(\frac{1}{\sqrt[2003]{2001}}\right).$$

Bởi vậy:
$$\lim_{n \to +\infty} u_{2n} = \sqrt[2003]{2001}, \quad \lim_{n \to +\infty} u_{2n+1} = \sqrt[2003]{2002^{2002}}, \quad \lim_{n \to +\infty} v_{2n} = \frac{1}{\sqrt[2003]{2002^{2002}}}, \quad \lim_{n \to +\infty} v_{2n+1} = \frac{1}{\sqrt[2003]{2001}}.$$

*Nhận xét.* Do sơ suất, yêu cầu chứng minh ở đề bài lần trước chưa chuẩn xác xin được sửa lại như trên. Thành thật xin lỗi bạn đọc. Các bạn có lời giải tốt đến từ Hà Nội, Hải Dương, Thanh Hóa, Nghệ An, Quảng Trị, Tp. HCM, Đồng Tháp, Bình Định, An Giang.  
*Nguyễn Minh Đức*

### Bài T11/315

*Cho tam giác $ABC$ với $BC = a, CA = b, AB = c$ và $\widehat{B} > \widehat{C}$. Chứng minh rằng điều kiện cần và đủ để $\widehat{A} = 2(\widehat{B} - \widehat{C})$ là $(b - c)(b + c)^2 = a^2 b$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/319/figures/giai-t11-315.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T11/315">
</figure>

**Lời giải.** *(Của bạn Phạm Huy Hoàng, 10T, THPT NK Trần Phú, Hải Phòng).*

Gọi $AD$ là phân giác của góc $\widehat{BAC}$ (hình vẽ). Ta có:
$$AD^2 = \frac{bc}{(b + c)^2}(b + c + a)(b + c - a). \qquad (*)$$
Vậy:
$$\widehat{A} = 2(\widehat{B} - \widehat{C}) \iff \frac{\widehat{A}}{2} + \widehat{C} = \widehat{B} \iff \widehat{ADB} = \widehat{ABD} \iff AB = AD \iff AB^2 = AD^2$$
$$\iff c^2 = \frac{bc}{(b + c)^2}(b + c + a)(b + c - a) \quad (\text{theo } (*))$$
$$\iff c(b + c)^2 = b\bigl((b + c)^2 - a^2\bigr) \iff (b - c)(b + c)^2 = a^2 b \quad (\text{đpcm}).$$

*Nhận xét.* Đây là bài toán dễ, ngoài lời giải trên còn có một vài lời giải thuần túy hình học. Các bạn có lời giải tốt đến từ Hà Nam, Quảng Trị, Thái Nguyên, Nghệ An, Vĩnh Phúc, Đồng Tháp.  
*Nguyễn Minh Hà*

### Bài T12/315

*Gọi $R$ là bán kính mặt cầu ngoại tiếp tứ diện $A_1 A_2 A_3 A_4$. Gọi $S_i$ là diện tích mặt đối diện với đỉnh $A_i$ ($i = 1, 2, 3, 4$) tương ứng. $M$ là điểm tùy ý trong không gian. Chứng minh rằng*
$$\frac{MA_1}{S_1} + \frac{MA_2}{S_2} + \frac{MA_3}{S_3} + \frac{MA_4}{S_4} \ge \frac{2\sqrt{3}}{R}. \qquad (1)$$

**Lời giải.** Kí hiệu: $A_2 A_3 = a_1, A_4 A_1 = a'_1$; $A_3 A_1 = a_2, A_4 A_2 = a'_2$; $A_1 A_2 = a_3, A_4 A_3 = a'_3$; $A_i A'_i = m_i$ ($i = 1, 2, 3, 4$), trong đó $A'_i$ là trọng tâm của mặt (tam giác) đối diện với đỉnh $A_i$, $G$ và $O$ lần lượt là trọng tâm và tâm mặt cầu ngoại tiếp tứ diện $A_1 A_2 A_3 A_4$. Đặt $\alpha = \sum\limits_{i=1}^3 (a_i^2 + {a'_i}^2)$.

Thế thì dễ thấy ta có các đẳng thức và BĐT sau đây:
- $GA_i = \dfrac{3}{4}m_i$ ($i = 1, 2, 3, 4$); $\sum\limits_{i=1}^4 m_i^2 = \dfrac{4}{9}\alpha$ (sử dụng công thức Lép-nít);
- $9m_4^2 = 3({a'_1}^2 + {a'_2}^2 + {a'_3}^2) - (a_1^2 + a_2^2 + a_3^2)$ $(2)$;
- $a_1^2 + a_2^2 + a_3^2 \ge 4S_4\sqrt{3}$ (và ba BĐT tương tự).

Để thiết lập BĐT $(1)$ cần tìm, ta sử dụng các đẳng thức và BĐT ở trên, ngoài ra ta cần chứng minh hai BĐT nữa:
$$16R^2 \ge \alpha \qquad (3)$$
$$\alpha\sqrt{\alpha} \ge 12\sqrt{12}\, S_i m_i \quad (i = 1, 2, 3, 4). \qquad (4)$$

Thật vậy, từ hệ thức $\sum\limits_{i=1}^4 \overrightarrow{GA_i} = \vec{0} \iff \sum\limits_{i=1}^4 \overrightarrow{OA_i} = 4\overrightarrow{OG}$, ta được:
$$16OG^2 = 16R^2 - \sum_{i=1}^3 (a_i^2 + {a'_i}^2) = 16R^2 - \alpha.$$
Suy ra $16R^2 \ge \alpha$, và $(3)$ được chứng minh.

Bây giờ, ta chứng minh BĐT $(4)$. Với $i = 4$, ta được $9m_4^2 = 3({a'_1}^2 + {a'_2}^2 + {a'_3}^2) - (a_1^2 + a_2^2 + a_3^2)$. Từ đó suy ra (sử dụng BĐT Cô-si với ba số dương):
$$3\alpha = 9m_4^2 + 4(a_1^2 + a_2^2 + a_3^2) \ge 9m_4^2 + 2\sqrt{3}\cdot 4S_4 + 2\sqrt{3}\cdot 4S_4 \ge 3\sqrt[3]{9m_4^2 \cdot 16\cdot 3 S_4^2 \cdot 4} = 36\sqrt[3]{S_4^2 m_4^2}$$
*(chú ý $3\alpha = 9m_4^2 + 4(a_1^2 + a_2^2 + a_3^2) \ge 9m_4^2 + 8\sqrt{3}S_4 + 8\sqrt{3}S_4 \ge 3\sqrt[3]{9m_4^2 \cdot 64\cdot 3 S_4^2} = 36\sqrt[3]{12 S_4^2 m_4^2}$)* và do đó, ta được BĐT $(4)$ cần tìm:
$$\alpha\sqrt{\alpha} \ge 12\sqrt{12}\, S_i m_i \quad (\forall i = 1, 2, 3, 4).$$

Từ $(3)$ và $(4)$ suy ra $4R\alpha \ge 12\sqrt{12}\, S_i m_i$, hay là $R\alpha \ge 3\sqrt{12}\, S_i m_i$ ($\forall i = 1, 2, 3, 4$).

Ta có:
$$\frac{MA_i}{S_i} = \frac{4MA_i \cdot GA_i}{3S_i m_i} \ge \frac{4\sqrt{12}\, MA_i \cdot GA_i}{R\alpha} \ge \frac{4\sqrt{12}\, \overrightarrow{MA_i}\cdot \overrightarrow{GA_i}}{R\alpha} = \frac{4\sqrt{12}\, \overrightarrow{MG}\cdot \overrightarrow{GA_i}}{R\alpha} + \frac{4\sqrt{12}\, GA_i^2}{R\alpha}. \qquad (5)$$

Cuối cùng, cộng theo từng vế $4$ BĐT dạng $(5)$ với $i = 1, 2, 3, 4$, ta thu được BĐT $(1)$ cần tìm (vì $\sum \overrightarrow{GA_i} = \vec{0}$ và $\sum GA_i^2 = \dfrac{9}{16}\sum m_i^2 = \dfrac{\alpha}{4}$).

Đẳng thức xảy ra khi và chỉ khi các đẳng thức xảy ra đồng thời ở các BĐT $(2), (3), (4)$ và do đó, khi và chỉ khi $A_1 A_2 A_3 A_4$ là một tứ diện đều.

*Nhận xét.* Số các bạn tham gia giải bài toán này khá ít, các bạn có lời giải tốt đến từ Bắc Giang, Phú Thọ, Nghệ An, Quảng Trị. Ngoài ra, bạn Trương Song Hào (THPT chuyên Lê Quý Đôn, Quảng Trị) còn đạt được kết quả mạnh hơn là $\sum\limits_{i=1}^4 \dfrac{MA_i}{S_i} \ge \dfrac{8\sqrt{3}}{\sqrt{\alpha}}$, và nhận xét BĐT $(1)$ được chuyển sang không gian từ BĐT phẳng $\dfrac{MA}{a} + \dfrac{MB}{b} + \dfrac{MC}{c} \ge \sqrt{3}$.  
*Nguyễn Đăng Phất*

### Bài L1/315

*Một vật nhỏ khối lượng $m_1 = 1\text{ kg}$ (coi như $1$ chất điểm) đặt trên vật thứ hai khối lượng $m_2 = 3\text{ kg}$ có độ dài $AB = l = 1\text{ (m)}$. Vật $m_2$ đặt trên bàn nằm ngang nhẵn, hệ số ma sát giữa $m_1$ và $m_2$ là $k = 0{,}1$ (hình vẽ). Vật $m_2$ cao $h = 0{,}8\text{ (m)}$. Lấy $g = 10\text{ m/s}^2$. Kéo $m_2$ với một lực không đổi nằm ngang có độ lớn $F = 10\text{ (N)}$. Hỏi sau bao lâu kể từ lúc bắt đầu kéo $m_1$ sẽ chạm mặt bàn và điểm chạm bàn cách $O$ một đoạn bao nhiêu? Cho biết ban đầu $m_1$ ở mép $A$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/319/figures/giai-l1-315.svg' | relative_url }}" alt="Hình vẽ lời giải Bài L1/315">
</figure>

**Lời giải.** Chọn chiều dương như hình vẽ. Khi vật $m_2$ chuyển động do tác dụng của lực $\vec{F}$ (về bên phải) thì $m_2$ chịu tác dụng của lực ma sát (do $m_1$ tác dụng) có cường độ $km_1 g$, có chiều hướng về bên trái. Gia tốc của $m_2$ so với bàn:
$$a_2 = \frac{F - km_1 g}{m_2} = 3\text{ (m/s}^2\text{)}.$$
Lực tác dụng lên $m_1$ gồm lực có cường độ $km_1 g$ (do $m_2$ tác dụng) hướng về bên phải và lực quán tính có cường độ $m_1 a_2$ hướng về bên trái. Gia tốc của $m_1$ so với $m_2$ là:
$$a_1 = \frac{km_1 g - m_1 a_2}{m_1} = -2\text{ (m/s}^2\text{)}$$
(chứng tỏ $m_1$ chuyển động về bên trái). Gia tốc của $m_1$ so với bàn là $a = a_1 + a_2 = 1\text{ m/s}^2$. Thời gian $m_1$ đi từ $A$ tới $B$ là:
$$t_1 = \sqrt{\frac{2l}{|a_1|}} = 1\text{ (s)}.$$
Từ $B$ vật $m_1$ chuyển động như một vật ném ngang với vận tốc $v_B = at_1 = 1\text{ m/s}$. Vật chạm bàn sau thời gian:
$$t_2 = \sqrt{\frac{2h}{g}} = 0{,}4\text{ (s)}.$$
Thời gian kể từ lúc bắt đầu kéo đến lúc $m_1$ chạm bàn là $T = t_1 + t_2 = 1{,}4\text{ (s)}$ và điểm chạm bàn cách $O$ một khoảng:
$$s = \frac{at_1^2}{2} + v_B t_2 = 0{,}9\text{ (m)}.$$

*Nhận xét.* Nhiều em ở Đắc Lắc, Bắc Ninh, Bắc Giang, Hà Tây, Yên Bái, Thanh Hóa, Hòa Bình, Phú Thọ, Ninh Bình, Nam Định, Quảng Bình, Vĩnh Phúc, Quảng Ngãi, Nghệ An có lời giải gọn và đúng.  
*Mai Anh*

### Bài L2/315

*Cắm nghiêng một thước thẳng $AB$ vào chậu nước (chiết suất của nước $n = \dfrac{4}{3}$). Mắt nhìn thẳng đứng xuống phần thước chìm trong nước gần $C$ ($C$ là giao điểm của thước với mặt nước) sẽ thấy thước bị "gãy" tại $C$ một góc $\beta$. Tìm giá trị cực đại của $\beta$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/319/figures/giai-l2-315.svg' | relative_url }}" alt="Hình vẽ lời giải Bài L2/315">
</figure>

**Lời giải.** Thực chất yêu cầu của bài toán là tìm góc nghiêng $\alpha$ của thước (so với mặt nước) để $\beta$ đạt giá trị cực đại. Mắt nhìn thẳng đứng vào đầu $B$ của thanh sẽ thấy ảnh $B'$ của thanh nằm trên đường $BH$ vuông góc với mặt nước. Ta có:
$$\frac{HB'}{HB} = \frac{1}{n}. \qquad (1)$$
Mặt khác, theo hình vẽ, ta lại có:
$$\frac{HB'}{HB} = \frac{\tan(\alpha - \beta)}{\tan\alpha}. \qquad (2)$$
Từ $(1)$ và $(2)$ suy ra:
$$\tan\beta = \frac{n - 1}{\tan\alpha + \dfrac{n}{\tan\alpha}}.$$
Áp dụng bất đẳng thức Cô-si cho biểu thức ở mẫu số, ta thấy $\beta$ đạt giá trị cực đại khi $\tan\alpha = \sqrt{n}$, tức là khi $\alpha \approx 49^\circ 6'$. Khi đó $\beta_{\max} \approx 8^\circ 12'$.

*Nhận xét.* Nhiều em ở Nghệ An, Thái Nguyên, Bắc Ninh, Bắc Giang, Nam Định, Vĩnh Phúc, Ninh Bình, Hải Dương, Thanh Hóa, Hưng Yên, Phú Thọ, Quảng Ngãi, Hà Tĩnh, Đắc Lắc có lời giải gọn và đúng.  
*Mai Anh*

---

### Thể lệ gửi bài cho Tạp chí Toán học & Tuổi trẻ

- Bài cần đánh máy hoặc viết tay sạch sẽ, không dập xóa, trên một mặt giấy. Hình vẽ rõ ràng. Không gửi bản photocopy. Nếu bài đã chế bản nên gửi kèm file.
- Mỗi bài dài không quá $2000$ chữ hoặc không quá $4$ trang A4 chế bản vi tính.
- Bài dịch cần gửi kèm bản photocopy bài gốc.
- Mỗi đề ra đều có kèm lời giải và không ghi $2$ đề trên cùng $1$ tờ giấy. Không nhận đề ra của học sinh phổ thông.
- Bài viết cho mục *Học sinh tìm tòi* cần có thẩm định của thầy giáo toán và xác nhận của Hiệu trưởng.
- Ghi đầy đủ họ và tên thật, địa chỉ để tiện liên hệ. Mỗi bài chỉ gửi một lần. Bài không đăng không trả lại bản thảo.
- Ảnh gửi đăng phải là ảnh màu, cỡ nhỏ nhất $9 \times 12$. Sau ảnh ghi rõ nội dung ảnh và tên người chụp.
- Đối với bài giải gửi dự thi, mỗi bài viết trên một tờ giấy riêng. Phía trên bên trái ghi số thứ tự của bài, bên phải ghi rõ họ tên, trường lớp, địa chỉ gia đình. Bài chỉ gửi về một địa chỉ: *Tạp chí Toán học và Tuổi trẻ, 187B Giảng Võ, Hà Nội*. Ngoài phong bì ghi rõ: *Dự thi giải toán số tạp chí...* Không gửi bài giải của nhiều số tạp chí trong cùng một phong bì. Bài gửi có dán tem. Không cần gửi thư bảo đảm.
- Thời hạn nhận bài giải *Đề ra kì này* là hai tháng tính từ cuối tháng số tạp chí đó. Các bài giải khác là $1$ tháng.

**THTT**
