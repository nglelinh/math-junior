---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 275)"
slug: "10-giai-bai-ky-truoc-275"
section: "Giải bài kì trước"
author: ""
issue: 279
month: "09"
year: 2000
magazine_pages: "14–22"
pages: "14–22"
lang: vi
permalink: /thtt/279/10-giai-bai-ky-truoc-275/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/279/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/275

**Đề bài.** Tìm mọi nghiệm nguyên của phương trình
$$\frac{x + y}{x^2 - xy + y^2} = \frac{3}{7}.$$

**Lời giải** *(của Đặng Thành Long, 9A, THCS Yên Phong, Bắc Ninh)*.

Giả sử $x, y \in \mathbb{Z}$ thỏa mãn $\dfrac{x+y}{x^2 - xy + y^2} = \dfrac{3}{7}$ hay
$$7(x + y) = 3(x^2 - xy + y^2) \qquad (1)$$
với các $x, y$ không đồng thời bằng $0$.

Đặt $p = x + y$, $q = x - y$ ta có $x = \dfrac{p+q}{2}$, $y = \dfrac{p-q}{2}$. Thay các $x, y$ này vào $(1)$ ta có:
$$28p = 3(p^2 + 3q^2). \qquad (2)$$
Từ đó suy ra $28p \mathbin{\vdots} 3$ hay $p \mathbin{\vdots} 3 \implies p = 3k$ ($k \in \mathbb{Z}$). Thay giá trị của $p$ vào $(2)$ ta có:
$$28k = 3(3k^2 + q^2). \qquad (3)$$
Suy ra $k \mathbin{\vdots} 3 \implies k = 3m$ ($m \in \mathbb{Z}$). Thay giá trị của $k$ vào $(3)$ ta được
$$28m = 27m^2 + q^2 \implies m(27m - 28) = -q^2 \le 0.$$
Từ đó suy ra $0 \le m \le \dfrac{28}{27}$. Vậy $m = 0$ hoặc $m = 1$.
- Với $m = 0$ thì $p = q = 0 \implies x = 0, y = 0$ (loại).
- Với $m = 1 \implies p = 9, q = \pm 1 \implies (x = 5, y = 4)$ hoặc $(x = 4, y = 5)$.

Vậy nghiệm nguyên của phương trình đã cho là $(x = 5, y = 4)$ hoặc $(x = 4, y = 5)$.

*Nhận xét.* Có rất nhiều bạn có lời giải tốt. *(TỐ NGUYÊN)*

## Bài T2/275

**Đề bài.** Cho $n + 1$ ($n \ge 2$) số thực $a_1, a_2, \dots, a_{n+1}$ khác $0$ thỏa mãn $a_k^2 = a_{k-1} a_{k+1}$ với mọi $k = 2, 3, \dots, n$. Tính $\dfrac{a_1^n + a_2^n + \dots + a_n^n}{a_2^n + a_3^n + \dots + a_{n+1}^n}$ theo $a_1$ và $a_{n+1}$.

**Lời giải** *(của bạn Nguyễn Tiến Việt, 8B, THCS Thái Nguyên, Nha Trang, Khánh Hòa và của nhiều bạn khác)*.

Từ $a_k^2 = a_{k-1} a_{k+1}$ ta có $\dfrac{a_{k-1}}{a_k} = \dfrac{a_k}{a_{k+1}}$ với mọi $k = 2, 3, \dots, n$.

Đặt $S = \dfrac{a_1}{a_2} = \dfrac{a_2}{a_3} = \dots = \dfrac{a_{n-1}}{a_n} = \dfrac{a_n}{a_{n+1}}$, ta có
$$S^n = \frac{a_1^n}{a_2^n} = \frac{a_2^n}{a_3^n} = \dots = \frac{a_{n-1}^n}{a_n^n} = \frac{a_n^n}{a_{n+1}^n} = \frac{a_1^n + a_2^n + \dots + a_n^n}{a_2^n + a_3^n + \dots + a_{n+1}^n}.$$
Mặt khác $S^n = \dfrac{a_1}{a_2} \cdot \dfrac{a_2}{a_3} \cdots \dfrac{a_{n-1}}{a_n} \cdot \dfrac{a_n}{a_{n+1}} = \dfrac{a_1}{a_{n+1}}$.

Vậy $\dfrac{a_1^n + a_2^n + \dots + a_n^n}{a_2^n + a_3^n + \dots + a_{n+1}^n} = \dfrac{a_1}{a_{n+1}}$.

*Nhận xét.* Có rất nhiều bạn giải giống như lời giải trên, nhưng tất cả các bạn đều quên rằng có thể xảy ra trường hợp $a_2^n + a_3^n + \dots + a_{n+1}^n = 0$ (chẳng hạn với $n = 2, a_1 = a_3 = 1, a_2 = -1$) khi đó tỉ số cần tính không xác định. *(VŨ ĐÌNH HÒA)*

## Bài T3/275

**Đề bài.** Cho các số thực $x, y, z$ nằm trong $[-2; 2]$. Chứng minh rằng:
$$2(x^6 + y^6 + z^6) - (x^4 y^2 + y^4 z^2 + z^4 x^2) \le 192.$$

**Lời giải.**

*Cách 1.* Từ giả thiết ta có $x^2, y^2, z^2 \in [0; 4]$
$$\implies \begin{cases} (4 - y^2)\left(4 + y^2 - \dfrac{x^4}{4}\right) \ge 0 \\ (4 - z^2)\left(4 + z^2 - \dfrac{y^4}{4}\right) \ge 0 \\ (4 - x^2)\left(4 + x^2 - \dfrac{z^4}{4}\right) \ge 0 \end{cases} \implies \begin{cases} x^4 + y^4 - \dfrac{x^4 y^2}{4} \le 16 & (1) \\ y^4 + z^4 - \dfrac{y^4 z^2}{4} \le 16 & (2) \\ z^4 + x^4 - \dfrac{z^4 x^2}{4} \le 16. & (3) \end{cases}$$
Cộng từng vế của $(1)$, $(2)$, $(3)$ ta có:
$$2(x^4 + y^4 + z^4) - \frac{1}{4}(x^4 y^2 + y^4 z^2 + z^4 x^2) \le 48 \implies 4(x^4 + y^4 + z^4) - \frac{1}{2}(x^4 y^2 + y^4 z^2 + z^4 x^2) \le 96. \quad (4)$$
Mặt khác, vì $0 \le x^2, y^2, z^2 \le 4$ nên $4x^4 \ge x^6; \, 4y^4 \ge y^6; \, 4z^4 \ge z^6$. Do đó:
$$4(x^4 + y^4 + z^4) \ge x^6 + y^6 + z^6. \qquad (5)$$
Từ $(4)$ và $(5)$ ta có:
$$x^6 + y^6 + z^6 - \frac{1}{2}(x^4 y^2 + y^4 z^2 + z^4 x^2) \le 96 \implies 2(x^6 + y^6 + z^6) - (x^4 y^2 + y^4 z^2 + z^4 x^2) \le 192.$$
Đẳng thức xảy ra $\iff (x^2; y^2; z^2) \in \{(4; 4; 4); (4; 4; 0); (4; 0; 4); (0; 4; 4)\} \iff (x; y; z) \in \{(\pm 2; \pm 2; \pm 2); (\pm 2; \pm 2; 0); (\pm 2; 0; \pm 2); (0; \pm 2; \pm 2)\}$.

*Cách 2.* Do vai trò bình đẳng của $x, y, z$ nên giả sử $|x| \le |y| \le |z| \le 2$. Khi đó:
$$\begin{cases} x^4(x^2 - y^2) \le 0 & (1) \\ x^2(x^4 - z^4) \le 0 & (2) \\ y^4(2y^2 - z^2) \le y^4 z^2 \le z^6 & (3) \end{cases}$$
$$\implies 2(x^6 + y^6 + z^6) - (x^4 y^2 + y^4 z^2 + z^4 x^2) \le 3z^6 \le 3 \cdot 2^6 = 192. \qquad (*)$$
Ta thấy $(*)$ trở thành đẳng thức $\iff |z| = 2$ và $(1), (2), (3)$ đồng thời trở thành đẳng thức, tức $|y| = |z| = 2$ và $|x| = 2$ hoặc $x = 0$, từ đó ta có kết quả như phần cuối cách 1.

*Nhận xét.* Nhiều bạn tìm các khả năng để đẳng thức xảy ra còn thiếu; một số bạn đã tổng quát hóa bài toán. Tòa soạn tuyên dương nhiều bạn có lời giải tốt đến từ Hà Nội, Hải Phòng, Nghệ An, Phú Thọ, Ninh Bình, Đồng Tháp, Hà Tây, Bạc Liêu, Vĩnh Phúc, Yên Bái, Bắc Giang, Hải Dương, TP Hồ Chí Minh, Bắc Ninh, Quảng Trị, Thanh Hóa... *(LÊ THỐNG NHẤT)*

## Bài T4/275

**Đề bài.** Chứng minh rằng $\triangle ABC$ với $BC = a, CA = b, AB = c$ là tam giác vuông khi xảy ra một trong các đẳng thức sau:
1. $\operatorname{tg}\dfrac{A}{2} = \dfrac{a}{b+c}$;
2. $\operatorname{tg}^2\dfrac{A}{2} = \dfrac{|b-c|}{b+c}$.

**Lời giải.**

*Cách 1.* Gọi $AD$ ($D \in BC$) là đường phân giác của góc $A$. Trên tia đối của tia $AB$ lấy điểm $E$ sao cho $AE = AC = b$. Dễ thấy $\angle BAD = \angle DAC = \angle ACE = \angle AEC$ nên $AD \parallel EC$. Kẻ đường thẳng $BK$ vuông góc với $BE$, cắt đường thẳng $EC$ ở $K$. Ta có:
$$\operatorname{tg}\frac{A}{2} = \operatorname{tg} E = \frac{BK}{BE} = \frac{BK}{b+c}. \qquad (1)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/279/figures/fig-10-t4-275.svg' | relative_url }}" alt="Hình vẽ minh họa bài T4/275">
</figure>

Không mất tính tổng quát giả sử $b \ge c$ thì $\angle ABD \ge \angle ACD \implies \angle ADB \le \angle ADC \implies \angle ADC$ vuông hoặc tù. Từ đó và từ $AD \parallel EC$ suy ra $\angle DCE$ là góc nhọn $(2)$.

1. Từ giả thiết $\operatorname{tg}\dfrac{A}{2} = \dfrac{a}{b+c}$ và $(1)$ suy ra $BK = a = BC$. Từ đó hoặc $K$ trùng với $C$ nghĩa là $\angle ABC = 90^\circ$, hoặc $\triangle BCK$ cân ở đỉnh $B$ nhưng điều này không xảy ra do $(2)$.
2. Với giả sử $b \ge c$ giả thiết trở thành $\operatorname{tg}^2\dfrac{A}{2} = \dfrac{b-c}{b+c}$. Kết hợp với $(1)$ có
$$\frac{BK^2}{(b+c)^2} = \frac{(b-c)(b+c)}{(b+c)^2} \implies BK^2 = b^2 - c^2.$$
Mặt khác $AK^2 = BK^2 + c^2$ nên $AK^2 = b^2 = AC^2$. Từ đó hoặc $K$ trùng với $C$ nghĩa là $\angle ABC = 90^\circ$, hoặc $\triangle ACK$ cân ở đỉnh $A$ nhưng điều này không xảy ra do $(2)$.

*Cách 2.* Giả sử đường tròn tâm $I$ bán kính $r$ nội tiếp $\triangle ABC$. Kẻ $IE \perp AC$ thì
$$\operatorname{tg}\frac{A}{2} = \frac{IE}{AE} = \frac{r}{p-a} = \frac{pr}{p(p-a)} = \frac{S}{p(p-a)} = \sqrt{\frac{(p-b)(p-c)}{p(p-a)}} = \sqrt{\frac{a^2 - (b-c)^2}{(b+c)^2 - a^2}}. \qquad (3)$$
1. Từ $\operatorname{tg}\dfrac{A}{2} = \dfrac{a}{b+c}$ và $(3)$ suy ra $\dfrac{a^2}{(b+c)^2} = \dfrac{a^2 - (b-c)^2}{(b+c)^2 - a^2}$. Rút gọn ta được $a^4 = (b^2 - c^2)^2$ hay $a^2 = |b^2 - c^2|$. Từ đó suy ra $\triangle ABC$ vuông ở $B$ hoặc $C$.
2. Từ $\operatorname{tg}^2\dfrac{A}{2} = \dfrac{|b-c|}{b+c}$ và $(3)$ suy ra $\dfrac{|b-c|}{b+c} = \dfrac{a^2 - (b-c)^2}{(b+c)^2 - a^2}$. Rút gọn ta được $(a^2 - |b^2 - c^2|)(b + c + |b-c|) = 0$. Do $b + c + |b-c| > 0$ nên $a^2 = |b^2 - c^2|$. Từ đó suy ra $\triangle ABC$ vuông ở $B$ hoặc $C$.

*Nhận xét.* Rất nhiều bạn biến đổi quá dài hoặc sử dụng công thức lượng giác bậc THPT. Tòa soạn khen ngợi các bạn có lời giải đúng và gọn hơn đến từ Yên Bái, Phú Thọ, Vĩnh Phúc, Nam Định, Hải Dương, Hà Nội, Nghệ An, Hà Tĩnh, Gia Lai, Kon Tum, Phú Yên, Khánh Hòa, TP Hồ Chí Minh, Bạc Liêu. *(VIỆT HẢI)*

## Bài T5/275

**Đề bài.** Cho tam giác $ABC$ có diện tích $S$ và $BC = a$. Trên cạnh $BC$ lấy điểm $D$ sao cho $\dfrac{DB}{DC} = k$. Tính diện tích tam giác có các đỉnh là tâm đường tròn ngoại tiếp các tam giác $ABC, ABD, ACD$ theo $a, k, S$.

**Lời giải.** Giả sử $k > 1$ và các góc $B, C$ nhọn. Gọi $O, O_1, O_2$ là tâm các đường tròn ngoại tiếp tam giác $ABC, ABD, ACD$ tương ứng. Suy ra $OO_1 \perp AB$ và $MA = MB$, $OO_2 \perp AC$ và $NA = NC$. Do $O_1MBE$ nội tiếp nên $\angle OO_1I = \angle ABH$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/279/figures/fig-10-t5-275.svg' | relative_url }}" alt="Hình vẽ minh họa bài T5/275">
</figure>

Từ đó $\triangle OO_1I \sim \triangle ABH$ nên
$$OO_1 = OI \times \frac{AB}{AH}. \qquad (1)$$
Ta lại có
$$OI = PE = \frac{2(PE + EB) - 2EB}{2} = \frac{BC - BD}{2} = \frac{CD}{2}.$$
Từ giả thiết suy ra $\dfrac{BC}{CD} = k + 1$ nên $CD = \dfrac{a}{k+1}$. Do đó $OI = \dfrac{a}{2(k+1)}$. Cùng với $(1)$ suy ra
$$OO_1 = \frac{a}{2(k+1)} \cdot \frac{AB}{AH}. \qquad (2)$$
Tương tự:
$$OO_2 = OK \times \frac{AC}{AH} = \frac{ak}{2(k+1)} \times \frac{AC}{AH}. \qquad (3)$$
Xét hai tam giác vuông $O_2OQ$ và $BAR$ có $\angle O_2OQ = \angle BAR$ (do $AMON$ là tứ giác nội tiếp). Do vậy $\triangle O_2OQ \sim \triangle BAR$. Suy ra
$$O_2Q = OO_2 \cdot \frac{BR}{AB}. \qquad (4)$$
Từ $(2), (3)$ và $(4)$ ta có:
$$S_{OO_1O_2} = \frac{1}{2} O_2Q \times OO_1 = \frac{1}{2} OO_2 \times \frac{BR}{AB} \times OO_1 = \frac{ka^2}{8(k+1)^2} \times \frac{BR \cdot AC}{AH^2} = \frac{ka^2}{8(k+1)^2} \times \frac{2S}{(2S/a)^2} = \frac{ka^4}{16S(k+1)^2}.$$
Khi $k < 1$ và $B$ hoặc $C$ tù vẫn có kết quả như trên.

*Nhận xét.* Giải tốt bài này có các bạn đến từ Phú Thọ, Hải Dương, Bắc Ninh, Hà Nội, Nghệ An, Kon Tum, Khánh Hòa, Đồng Nai. *(VŨ KIM THỦY)*

## Bài T6/275

**Đề bài.** Khai triển $f(x) = (1 + x + x^2 + \dots + x^{1000})^{1000}$ được đa thức $f(x) = a_0 + a_1 x + a_2 x^2 + \dots + a_{10^6} x^{10^6}$. Tính $S = a_0 + a_1 + a_2 + \dots + a_{1000}$.

**Lời giải** *(của nhiều bạn)*.

Trước hết chúng ta chứng minh kết quả sau:

**Bổ đề.** Cho hai số tự nhiên $n, k$. Xét tập hợp
$$H_{n,k} = \{(x_0, x_1, \dots, x_n) \mid x_0, x_1, \dots, x_n \in \mathbb{N}, \; x_0 + x_1 + \dots + x_n = k\}.$$
Ta có $|H_{n,k}| = C_{n+k}^n$ (kí hiệu $|A|$ là số phần tử của tập hợp $A$).

Ta chứng minh bổ đề trên bằng quy nạp toán học theo $n$.
- Khi $n = 0$ thì $H_{0,k} = \{k\}$, $|H_{0,k}| = 1 = C_k^0$, khẳng định đúng.
- Giả sử khẳng định đã đúng đến $(n-1)$, $n \ge 1$. Xét phân hoạch $H_{n,k} = B_0 \cup B_1 \cup \dots \cup B_k$, trong đó $(x_0, x_1, \dots, x_n) \in B_j$ nếu $x_n = j$. Theo quy nạp ta có $|B_j| = |H_{n-1, k-j}| = C_{n-1+k-j}^{n-1}$ với mọi $j = 0, 1, \dots, k$. Dùng công thức $C_m^{i-1} + C_m^i = C_{m+1}^i$ ta có:
$$|H_{n,k}| = \sum_{j=0}^k |B_j| = \sum_{j=0}^k C_{n-1+k-j}^{n-1} = \sum_{j=0}^k \left(C_{n+k-j}^n - C_{n-1+k-j}^n\right) = C_{n+k}^n \quad (\text{đpcm}).$$

Trở lại bài toán của chúng ta ở dạng tổng quát sau: $m, n \in \mathbb{N}$, khai triển $f(x) = (1 + x + x^2 + \dots + x^m)^{n+1}$ được đa thức $f(x) = a_0 + a_1 x + \dots + a_{m(n+1)} x^{m(n+1)}$. Viết cụ thể khai triển của $f(x)$ ta có $a_i = |H_{n,i}| = C_{n+i}^n$ với mọi $i = 0, 1, \dots, m$ ($|H_{n,i}| > a_i$ nếu $i \ge m + 1$). Nói riêng:
$$a_0 + a_1 + \dots + a_m = \sum_{i=0}^m C_{n+i}^n = \sum_{i=0}^m \left(C_{n+1+i}^{n+1} - C_{n+i}^{n+1}\right) = C_{n+1+m}^{n+1}.$$
Bài toán của chúng ta là trường hợp $n + 1 = m = 1000$, do đó $S = C_{2000}^{1000}$.

*Nhận xét.* Có 47 bạn gửi lời giải tới Tòa soạn, hầu hết các bạn giải đúng; hoan nghênh các bạn học sinh lớp 10 ở Lào Cai, Hà Nội, Hải Dương, Nam Định, Thanh Hóa, TP Hồ Chí Minh đã có lời giải tốt. *(NGUYỄN MINH ĐỨC)*

## Bài T7/275

**Đề bài.** Với những số $a$ ($a > 1$) nào thì $x^a \le a^x$ với mọi $x > 1$?

**Lời giải** *(của đa số các bạn)*.

Với $x > 1$ thì
$$x^a \le a^x \iff a \ln x \le x \ln a \iff f(x) \le f(a) \quad \text{với } f(x) = \frac{\ln x}{x}, \; x > 1.$$
Ta có $f'(x) = \dfrac{1 - \ln x}{x^2}$, $f'(x) = 0$ khi $x = e$.

Nhận xét rằng $f'(x) > 0$ khi $1 < x < e$ và $f'(x) < 0$ khi $x > e$ nên $f(x) < f(e)$ với mọi $1 < x \ne e$. Suy ra, nếu $1 < a \ne e$ thì $f(a) < f(e)$, không thỏa mãn điều kiện bài ra. Vậy $a = e$ là giá trị cần tìm.

*Nhận xét.* Rất đông các bạn học sinh trên cả nước (Bình Thuận, Hà Giang, Bắc Giang, Ninh Bình, Quảng Bình, TP Hồ Chí Minh, Đà Nẵng, Nam Định, Hà Tây, Hải Dương, Hà Nội, Hà Tĩnh, Nghệ An, Gia Lai, Quảng Trị, Thanh Hóa, Phú Thọ, Vĩnh Phúc, Bắc Ninh, Đắk Lắk, Yên Bái) có lời giải tốt. *(NGUYỄN VĂN MẬU)*

## Bài T8/275

**Đề bài.** Tìm giá trị nhỏ nhất của hàm số $f(x) = \cos^4 x + \sin^2 x + \cos x \sin x$.

**Lời giải.**
$$f(x) = \left(\frac{1 + \cos 2x}{2}\right)^2 + \frac{1 - \cos 2x}{2} + \frac{\sin 2x}{2} = \frac{1}{4} + \frac{\cos^2 2x}{4} + \frac{1}{2} + \frac{\sin 2x}{2} = -\frac{\sin^2 2x}{4} + \frac{\sin 2x}{2} + 1.$$
Đặt $t = \sin 2x$, $-1 \le t \le 1$. Bài toán quy về tìm giá trị nhỏ nhất của $g(t) = -\dfrac{t^2}{4} + \dfrac{t}{2} + 1$ trên $[-1; 1]$. Dễ thấy giá trị nhỏ nhất là $g(-1) = \dfrac{1}{4}$ đạt được khi $t = -1 \iff \sin 2x = -1 \iff x = -\dfrac{\pi}{4} + k\pi$ ($k$ nguyên).

*Nhận xét.* Tòa soạn nhận được rất nhiều thư của các bạn tham gia giải bài toán này, tất cả đều giải đúng. Một số bạn nhận xét giá trị lớn nhất của hàm số trên là $g(1) = \dfrac{5}{4}$. *(ĐẶNG HÙNG THẮNG)*

## Bài T9/275

**Đề bài.** Cho tam giác $ABC$ với các đường phân giác trong $AA', BB', CC'$. Tam giác $ABC$ ngoại tiếp đường tròn tâm $I$, bán kính $r$ và nội tiếp đường tròn tâm $O$ bán kính $R$. Gọi $Q$ là tâm đường tròn bàng tiếp góc $A$ của tam giác $ABC$. Chứng minh rằng:
1. $IK = \dfrac{Rr}{OQ}$, trong đó $IK$ là khoảng cách từ $I$ đến $B'C'$; *(i)*
2. $IA' + IB' + IC' \ge 6r\sqrt{\dfrac{3R}{11R + 2r}}$. *(ii)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/279/figures/fig-10-t9-275.svg' | relative_url }}" alt="Hình vẽ minh họa bài T9/275">
</figure>

**Lời giải** *(Dựa theo Hoàng Ngọc Minh, 9C, THCS Việt Trì, Phú Thọ)*.

1. Gọi $S$ và $S'$ lần lượt là trung điểm cung $ACB$ và cung $AB$ không chứa $C$, thế thì $SS'$ đi qua $O$ và $SO \perp AB$ ở trung điểm $P$ của cạnh $AB$, $CS'$ là đường phân giác của $\angle ACB$ nên đi qua $C'$. Từ đó đường phân giác ngoài $CQ$ của góc $\angle ACB$ đi qua $S$.

Dựng $IJ \perp AB$ ở $J$ và $IK \perp B'C'$ ở $K$, ta sẽ chứng minh rằng $\triangle IJK \sim \triangle OQS$. Thật vậy, $IJC'K$ và $CC'PS$ là những tứ giác nội tiếp nên ta có:
$$\angle IKJ = \angle CC'B = \angle OSQ. \qquad (1)$$
Lại dựng $QE \perp AB$ ở $E$, $QF \perp AC$ ở $F$ và $OM \perp QE$ ở $M$, $ON \perp QF$ ở $N$ thế thì ta có:
$$\angle B'AC' = \angle CAB = \angle NOM. \qquad (2)$$
Đặt $BC = a, CA = b, AB = c, a + b + c = 2p$; dễ thấy $AE = AF = p$. Từ đó suy ra:
$$OM = PE = p - \frac{c}{2} = \frac{a+b}{2}, \qquad ON = p - \frac{b}{2} = \frac{c+a}{2}. \qquad (3)$$
Theo tính chất đường phân giác, dễ dàng tính được:
$$AB' = \frac{bc}{c+a}, \qquad AC' = \frac{bc}{a+b}.$$
Từ đó ta được:
$$\frac{AB'}{AC'} = \frac{a+b}{c+a}. \qquad (4)$$
Từ $(2), (3)$ và $(4)$ ta được: $\triangle AB'C' \sim \triangle OMN$ $(5)$.

Từ đó suy ra: $\angle AC'B' = \angle ONM = \angle OQM$ (do $OMQN$ là tứ giác nội tiếp) $(6)$.

Mặt khác, $EQCC'$ là tứ giác nội tiếp nên ta được: $\angle AC'C = \angle CQE = \angle SQM$ $(7)$.

Từ $(6)$ và $(7)$ suy ra: $\angle SQO = \angle IC'K = \angle IJK$ (do tứ giác $IJC'K$ nội tiếp) $(8)$.

Cuối cùng, từ $(1)$ và $(8)$ ta suy ra $\triangle IJK \sim \triangle OQS$. Từ đó ta được:
$$\frac{IK}{OS} = \frac{IJ}{OQ} \implies IK = \frac{OS \cdot IJ}{OQ} = \frac{Rr}{OQ}. \qquad (i)$$
Gọi $IL, IT$ lần lượt là khoảng cách từ $I$ đến $C'A', A'B'$. Chứng minh tương tự như trên, gọi $d_A, d_B, d_C$ lần lượt là khoảng cách từ $O$ đến tâm đường tròn bàng tiếp các góc $A, B, C$ của tam giác $ABC$, ta được:
$$IK = \frac{Rr}{d_A}, \qquad IL = \frac{Rr}{d_B}, \qquad IT = \frac{Rr}{d_C}.$$

2. Áp dụng BĐT Écđôsơ trong tam giác $A'B'C'$ ta có:
$$IA' + IB' + IC' \ge 2(IK + IL + IT) = 2Rr\left(\frac{1}{d_A} + \frac{1}{d_B} + \frac{1}{d_C}\right). \qquad (9)$$
Dấu đẳng thức xảy ra khi và chỉ khi tam giác $A'B'C'$ đều nhận $I$ làm trọng tâm.

Theo BĐT Bunhiacốpxki ta được $3(d_A^2 + d_B^2 + d_C^2) \ge (d_A + d_B + d_C)^2$, suy ra:
$$d_A + d_B + d_C \le \sqrt{3(d_A^2 + d_B^2 + d_C^2)}. \qquad (10)$$
Sử dụng các công thức Ơle đã biết $r_a + r_b + r_c = 4R + r$ và $d_A^2 = R^2 + 2Rr_a$, $d_B^2 = R^2 + 2Rr_b$, $d_C^2 = R^2 + 2Rr_c$ (trong đó $r_a, r_b, r_c$ lần lượt là bán kính đường tròn bàng tiếp các góc $A, B, C$) được:
$$d_A^2 + d_B^2 + d_C^2 = 3R^2 + 2R(r_a + r_b + r_c) = 3R^2 + 2R(4R + r) = 11R^2 + 2Rr. \qquad (11)$$
Từ $(10)$ và $(11)$ ta được:
$$d_A + d_B + d_C \le \sqrt{3(11R^2 + 2Rr)}. \qquad (12)$$
Mặt khác, lại có $(d_A + d_B + d_C)\left(\dfrac{1}{d_A} + \dfrac{1}{d_B} + \dfrac{1}{d_C}\right) \ge 9$ $(13)$. Từ $(12)$ và $(13)$ suy ra:
$$\frac{1}{d_A} + \frac{1}{d_B} + \frac{1}{d_C} \ge \frac{9}{\sqrt{3(11R^2 + 2Rr)}}. \qquad (14)$$
Cuối cùng từ $(9)$ và $(14)$ ta thu được BĐT $(ii)$ cần tìm. Dấu đẳng thức xảy ra trong tất cả các hệ thức trên khi và chỉ khi $ABC$ là tam giác đều.

*Nhận xét.* Duy có bạn Hoàng Ngọc Minh chỉ sử dụng kiến thức hình học THCS để thiết lập $(i)$; bạn Nguyễn Thanh Hải (11A1, THPT chuyên Vĩnh Phúc) dùng định lí hàm số sin rất nhanh gọn. *(NGUYỄN ĐĂNG PHÁT)*

## Bài T10/275

**Đề bài.** Trên mặt phẳng $P$ cho đường tròn đường kính $AB$. Lấy điểm $C$ trên tia $AB$ sao cho $AC = 2AB$. Một đường thẳng qua $C$ cắt đường tròn tại $M$ và $N$. Dựng điểm $D$ sao cho $DB = AB$ và $DB$ vuông góc với mặt phẳng $P$. Chứng minh rằng:
$$\sin^2 \angle BDM + \sin^2 \angle BDN = \frac{1}{2}.$$

**Lời giải** *(của bạn Tô Minh Hoàng, 11T, THNK Hải Dương)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/279/figures/fig-10-t10-275.svg' | relative_url }}" alt="Hình vẽ minh họa bài T10/275">
</figure>

Ta có:
$$CM \cdot CN = CB \cdot CA = 2CB^2 = CB^2 + DB^2 = CD^2$$
$$\implies \frac{CM}{CD} = \frac{CD}{CN} \implies \triangle CMD \sim \triangle CDN$$
$$\implies \frac{MD}{DN} = \frac{CD}{CN} \implies \frac{DM^2}{DN^2} = \frac{CD^2}{CN^2} \implies \frac{DM^2}{DN^2} = \frac{2CB^2}{CN^2}. \qquad (1)$$
Ta có $\triangle CMB \sim \triangle CAN \implies \dfrac{CB}{CN} = \dfrac{BM}{NA}$ $(2)$.

Từ $(1)$ và $(2)$ suy ra:
$$\frac{DM^2}{DN^2} = \frac{2BM^2}{AN^2} \implies \frac{BM^2}{DM^2} = \frac{AN^2}{2DN^2}.$$
Vậy:
$$\sin^2 \angle BDM + \sin^2 \angle BDN = \frac{BM^2}{DM^2} + \frac{BN^2}{DN^2} = \frac{AN^2}{2DN^2} + \frac{BN^2}{DN^2} = \frac{(AN^2 + BN^2) + BN^2}{2DN^2} = \frac{AB^2 + BN^2}{2DN^2} = \frac{BD^2 + BN^2}{2DN^2} = \frac{DN^2}{2DN^2} = \frac{1}{2}.$$

*Nhận xét.* Nhiều bạn tham gia giải bài toán này với các cách giải khác nhau, tất cả đều giải đúng. *(NGUYỄN MINH HÀ)*

## Bài L1/275

**Đề bài.** Một đoạn mạch $AB$ gồm có nguồn $(\varepsilon, r)$ trong đó $\varepsilon = 36\text{V}$, $r = 1\,\Omega$, các điện trở $R_1 = 8\,\Omega$; $R_2 = 18\,\Omega$ mắc theo sơ đồ như trên hình. Có các bóng đèn rời: $\text{Đ}_1$: $10\text{V} - 5\text{W}$; $\text{Đ}_2$: $10\text{V} - 4\text{W}$ và $\text{Đ}_3$: $8\text{V} - 6\text{W}$. Hãy chỉ ra các phương án mắc các bóng đèn trên vào cụm $AB$ để chúng sáng bình thường (mỗi phương án phải có đủ cả ba bóng đèn). Tính các điện trở phụ có mặt trong các phương án đó.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/279/figures/fig-10-l1-275.svg' | relative_url }}" alt="Sơ đồ mạch điện bài L1/275">
</figure>

**Hướng dẫn giải.** Về nguyên tắc có thể đề ra nhiều phương án khác nhau với số điện trở phụ được lựa chọn một cách tương ứng. Ở đây ta chỉ xét các phương án tối ưu (với số điện trở phụ ít nhất, các điện trở phụ này có trị số hợp lí để đảm bảo công suất tiêu thụ ở các điện trở phụ là ít nhất).

Kí hiệu $I_1$ là cường độ dòng điện qua mạch gồm các đèn và điện trở phụ, ta có:
$$I = I_1 + I_2; \quad U_{AB} = I_2 R_2 = \varepsilon - I(r + R_1). \quad \text{Suy ra: } U_{AB} = 24 - 6I_1.$$
Cường độ định mức của các đèn:
$$I_{d1} = \frac{P}{U} = 0{,}5\text{A}; \quad I_{d2} = 0{,}4\text{A}; \quad I_{d3} = 0{,}75\text{A}.$$
Do đó để các đèn sáng bình thường, không thể mắc nối tiếp các đèn. Suy ra phải có $I_1 > I_{d1} + I_{d2} = 0{,}9\text{A} \iff U_{AB} = 24 - 6I_1 < 18{,}6\text{V} \iff U_{AB} = 10 + 8 = 18(\text{V})$ (phương án a), hoặc $U_{AB} = 10(\text{V})$ (phương án b).

Suy ra $I_{1a} = 1\text{A}$ và $I_{1b} = \dfrac{7}{3}\text{A}$.
- **Với phương án a**, mắc như sau: $(\text{Đ}_1 \parallel \text{Đ}_2 \parallel R_4)\text{ nt }(\text{Đ}_3 \parallel R_3)$; khi đó
$$R_4 = \frac{U_{d1}}{I_{1a} - I_{d1} - I_{d2}} = \frac{10}{0{,}1} = 100\,\Omega, \qquad R_3 = \frac{U_{d3}}{I_{1a} - I_{d3}} = \frac{8}{0{,}25} = 32\,\Omega.$$
- **Với phương án b**, mắc như sau: $(\text{Đ}_1 \parallel \text{Đ}_2 \parallel (\text{Đ}_3\text{ nt }R_3) \parallel R_4)$; khi đó
$$R_4 = \frac{U_{d1}}{I_{1b} - (I_{d1} + I_{d2} + I_{d3})} = 14{,}6\,\Omega; \qquad R_3 = \frac{U_{d1} - U_{d3}}{I_{d3}} = \frac{8}{3}\,\Omega.$$

*(MAI ANH)*

## Bài L2/275

**Đề bài.** Có hai thấu kính hội tụ $L_1$ và $L_3$ đặt cùng trục chính cách nhau $70\text{cm}$. Vật sáng $AB$ đặt trước $L_1$ (phía không có $L_3$) ta được ảnh $A'B'$ nằm sau $L_3$, lớn gấp $6$ lần vật và $AA' = 370\text{cm}$ (hình vẽ). Đặt thêm thấu kính $L_2$ tại $O_2$ (giữa $O_1$ và $O_3$) cùng trục chính với hai thấu kính trên.
- Với $O_1O_2 = 36\text{cm}$ thì ảnh $A'B'$ không đổi.
- Với $O_1O_2 = 46\text{cm}$ thì ảnh $A'B'$ ra xa vô cùng.

Hỏi $O_1O_2$ bằng bao nhiêu thì độ lớn ảnh $A'B'$ không đổi khi $AB$ tịnh tiến trước $L_1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/279/figures/fig-10-l2-275.svg' | relative_url }}" alt="Sơ đồ hệ thấu kính L1, L2, L3 bài L2/275">
</figure>

**Hướng dẫn giải.** Khi chưa đặt $L_2$, sơ đồ tạo ảnh:
$$AB \xrightarrow[d_1 \qquad d'_1]{L_1} A_0 B_0 \xrightarrow[d_3 \qquad d'_3]{L_3} A'B'.$$
Theo đề bài:
$$d_1 + d'_3 = d_1 + \frac{d_3 f_3}{d_3 - f_3} = AA' - O_1O_3 = 300\text{ (cm)}; \qquad d_3 = O_1O_3 - d'_1 = 70 - \frac{d_1 f_1}{d_1 - f_1};$$
$$k = \frac{f_1}{f_1 - d_1} \cdot \frac{f_3}{f_3 - d_3} = 6.$$
Suy ra:
$$f_1 = \frac{84 d_1}{144 + d_1}; \qquad d'_1 = \frac{84 d_1}{60 + d_1}; \qquad f_3 = \frac{4200 - 14 d_1}{74 + d_1}. \qquad (1)$$
Khi đặt thêm $L_2$, sơ đồ tạo ảnh:
$$AB \xrightarrow[d_1 \qquad d'_1]{L_1} A_1 B_1 \xrightarrow[d_2 \qquad d'_2]{L_2} A_2 B_2 \xrightarrow[d_3 \qquad d'_3]{L_3} A'B'.$$
- Theo đề bài, khi $O_1O_2 = 36\text{cm}$, ảnh $A'B'$ không đổi $\implies L_2$ không có tác dụng trong hệ, nghĩa là $A_0B_0 \equiv A_1B_1 \equiv A_2B_2 \iff d_2 = d'_2 = 0$; khi đó $d'_1 = O_1O_2 = 36\text{cm} \implies$ (theo $(1)$) $d_1 = 45\text{cm} \implies f_1 = 20\text{cm}; \, f_3 = 30\text{cm}$.
- Theo đề bài khi $O_1O_2 = 46\text{cm}$ thì $d'_3 = \infty \implies d_3 = f_3 = 30\text{cm} \implies d'_2 = O_2O_3 - d_3 = 70 - 46 - 30 = -6\text{ (cm)}$; $d_2 = O_1O_2 - d'_1 = 10\text{ (cm)} \implies f_2 = \dfrac{d_2 d'_2}{d_2 + d'_2} = -15\text{ (cm)}$.
- Đặt $O_1O_2 = l$, ta có:
$$d'_1 = \frac{d_1 f_1}{d_1 - f_1} = \frac{20 d_1}{d_1 - 20}; \qquad d_2 = l - d'_1 = \frac{l d_1 - 20l - 20 d_1}{d_1 - 20};$$
$$d'_2 = \frac{d_2 f_2}{d_2 - f_2} = \frac{-15 l d_1 + 300l + 300 d_1}{l d_1 - 5 d_1 - 20l - 300}; \qquad d_3 = l - d'_2; \; d'_3 = \frac{d_3 f_3}{d_3 - f_3}$$
$$\implies k = -\frac{d'_1 d'_2 d'_3}{d_1 d_2 d_3} = \frac{900}{d_1(l^2 - 60l + 500) + 21000 + 800l - 20l^2}.$$
Để $A'B'$ có độ lớn không đổi, tức là $k$ không đổi, khi vị trí $AB$ thay đổi phải có:
$$l^2 - 60l + 500 = 0 \implies l = 10\text{cm} \text{ hoặc } l = 50\text{cm}.$$

*(MAI ANH)*

---

**Đón đọc Tạp chí TH&TT số 280:** Tạp chí số 280 sẽ thông báo kết quả cuộc thi Vui hè 2000; giới thiệu đề thi tuyển sinh môn Toán của trường Đại học Kinh tế Quốc dân Hà Nội năm 2000, đề thi Olympic toán THPT đồng bằng sông Cửu Long năm 1999, đề thi Olympic toán của Áo và Ba Lan; làm quen với chữ kí điện tử và tập hợp mờ. *(THTT)*
