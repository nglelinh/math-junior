---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 312)"
slug: "09-giai-bai-ky-truoc-312"
section: "Giải bài kì trước"
author: "Ban biên tập THTT"
issue: 316
month: "10"
year: 2003
magazine_pages: "12–19"
pages: "12–19"
lang: vi
permalink: /thtt/316/09-giai-bai-ky-truoc-312/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/316/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

### Bài T1/312 (Lớp 6)

*Viết số $1^1 + 2^2 + 3^3 + \dots + 999^{999} + 1000^{1000}$ trong hệ thập phân. Tìm ba chữ số đầu tiên bên trái của số đó.*

**Lời giải.** Đặt $A = 1^1 + 2^2 + 3^3 + \dots + 998^{998} + 999^{999} + 1000^{1000}$.

Đặt $B = 1000^{1000} = 10^{3000} = 1000\dots0$ gồm $3001$ chữ số, mà bốn chữ số đầu bên trái là $1000$ $(1)$.

Đặt
$$C = 1000^1 + 1000^2 + 1000^3 + \dots + 1000^{998} + 1000^{999} + 1000^{1000}$$
$$= 10^3 + 10^6 + 10^9 + \dots + 10^{2994} + 10^{2997} + 10^{3000} = 100100100\dots1000$$
gồm $3001$ chữ số mà bốn chữ số đầu bên trái là $1001$ $(2)$.

Vì $B < A < C$ mà $B, C$ đều có $3001$ chữ số nên từ $(1)$ và $(2)$ suy ra $A$ có $3001$ chữ số và ba chữ số đầu bên trái của $A$ là $100$.

*Nhận xét.* Nhiều bạn học sinh lớp 6 tại Phú Thọ, Hải Dương, Hải Phòng, Nghệ An, Khánh Hòa, Đắk Lắk có lời giải đúng. — *VÂN KHANH*

### Bài T2/312 (Lớp 7)

*Chứng minh rằng nếu các số $a, b, c, x, y, z$ thỏa mãn điều kiện*
$$\frac{bz + cy}{x(-ax + by + cz)} = \frac{cx + az}{y(ax - by + cz)} = \frac{ay + bx}{z(ax + by - cz)} \qquad (1)$$
*thì*
$$\frac{x}{a(b^2 + c^2 - a^2)} = \frac{y}{b(a^2 + c^2 - b^2)} = \frac{z}{c(a^2 + b^2 - c^2)}.$$

**Lời giải** *(theo bạn Bùi Thị Thanh Thủy, 7B, THCS Nam Trạch, Bố Trạch, Quảng Bình)*.

Nhân mỗi tỉ số ở giả thiết $(1)$ với $xyz$ đồng thời áp dụng tính chất của dãy tỉ số bằng nhau thì được:
$$\frac{c(x^2 + y^2) + z(ax + by)}{c} = \frac{a(y^2 + z^2) + x(by + cz)}{a} = \frac{b(z^2 + x^2) + y(cz + zx)}{b}.$$
Trừ ở mỗi tỉ số trên đi một lượng là $(x^2 + y^2 + z^2)$ sẽ có:
$$\frac{z(ax + by - cz)}{c} = \frac{x(by + cz - ax)}{a} = \frac{y(cz + ax - by)}{b}.$$
Nhân các đẳng thức trên với các đẳng thức của $(1)$ tương ứng được kết quả:
$$\frac{ay + bx}{c} = \frac{bz + cy}{a} = \frac{cx + az}{b} = \frac{1}{M}.$$
Suy ra:
$$\begin{cases} c^2 = (ay + bx) \cdot c \cdot M \\ b^2 = (cx + az) \cdot b \cdot M \\ a^2 = (bz + cy) \cdot a \cdot M \end{cases} \implies \begin{cases} b^2 + c^2 - a^2 = 2bc \cdot x \cdot M \\ c^2 + a^2 - b^2 = 2ca \cdot y \cdot M \\ a^2 + b^2 - c^2 = 2ab \cdot z \cdot M. \end{cases}$$
Vậy ta có:
$$\frac{x}{a(b^2 + c^2 - a^2)} = \frac{y}{b(a^2 + c^2 - b^2)} = \frac{z}{c(a^2 + b^2 - c^2)} = \frac{1}{2abc \cdot M} \quad (\text{đpcm}).$$

*Nhận xét.* Ngoài bạn Bùi Thị Thanh Thủy, các bạn ở Thanh Hóa, Khánh Hòa, Đắk Lắk cũng có lời giải tốt. — *HỒ QUANG VINH*

### Bài T3/312

*Cho số nguyên dương $n > 1$ thỏa mãn $3^n - 1$ chia hết cho $n$, chứng minh rằng $n$ là số chẵn.*

**Lời giải.** Gọi $p$ là ước số nguyên tố bé nhất của $n$. Vì $3^n - 1$ chia hết cho $n$ nên cũng chia hết cho $p$, suy ra $3^n \equiv 1 \pmod p$ và $p \ne 3$ $(1)$. Gọi $d$ là số nguyên dương bé nhất sao cho $3^d \equiv 1 \pmod p$. Giả sử $n = kd + r$ với $0 \le r \le d - 1$ thì $3^n = 3^{kd} \cdot 3^r \equiv 3^r \pmod p$. Từ đó và $(1)$ có $3^r \equiv 1 \pmod p$. Theo cách chọn $d$ thì $r = 0$ nên $n \;\vdots\; d$ $(2)$. Theo định lí nhỏ Phec-ma thì $3^{p-1} \equiv 1 \pmod p$. Lập luận như trên suy ra $(p - 1) \;\vdots\; d$ $(3)$. Nếu $d > 1$ thì $d$ có ước số nguyên tố $q$ mà $q$ là ước của $n$ theo $(2)$, đồng thời $q$ nhỏ hơn $p$ theo $(3)$, trái với cách chọn $p$. Vậy $d = 1$ tức là $3 \equiv 1 \pmod p \implies 2 \equiv 0 \pmod p \implies p = 2$ là ước của $n$. Vậy $n$ là số chẵn.

*Nhận xét.* 1) Hầu hết các bạn giải theo cách trên. Theo cách giải này có thể thay số $3$ bằng số nguyên tố lẻ $a$. 2) Nhiều bạn tại Phú Thọ, Vĩnh Phúc, Hà Tây, Hà Nội, Thái Bình, Hải Dương, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Trị, Thừa Thiên – Huế, Khánh Hòa có lời giải tốt. — *VIỆT HẢI*

### Bài T4/312

*Tìm các nghiệm số dương của hệ phương trình:*
$$\begin{cases} \dfrac{3x}{x+1} + \dfrac{4y}{y+1} + \dfrac{2z}{z+1} = 1 & (1) \\[6pt] 8^9 \cdot x^3 \cdot y^4 \cdot z^2 = 1 & (2) \end{cases}$$

**Lời giải.** Từ $(1)$ có $\dfrac{2x}{x+1} + \dfrac{4y}{y+1} + \dfrac{2z}{z+1} = \dfrac{1}{x+1}$.

Sử dụng BĐT Cô-si cho 8 số được:
$$\frac{1}{x+1} = \frac{x}{x+1} + \frac{x}{x+1} + \frac{y}{y+1} + \frac{y}{y+1} + \frac{y}{y+1} + \frac{y}{y+1} + \frac{z}{z+1} + \frac{z}{z+1} \ge 8\sqrt[8]{\frac{x^2 y^4 z^2}{(x+1)^2 (y+1)^4 (z+1)^2}}.$$

Tương tự:
$$\frac{1}{1+y} \ge 8\sqrt[8]{\frac{y^3 x^3 z^2}{(y+1)^3 (x+1)^3 (z+1)^2}}, \qquad \frac{1}{1+z} \ge 8\sqrt[8]{\frac{x^3 y^4 z}{(x+1)^3 (y+1)^4 (z+1)}}.$$

Từ ba BĐT trên có:
$$\left(\frac{1}{1+x}\right)^3 \left(\frac{1}{y+1}\right)^4 \left(\frac{1}{1+z}\right)^2 \ge 8^9 \sqrt[8]{\frac{x^{24} y^{32} z^{16}}{(x+1)^{24} (y+1)^{32} (z+1)^{16}}} = 8^9 \frac{x^3 y^4 z^2}{(x+1)^3 (y+1)^4 (z+1)^2}$$
suy ra
$$x^3 y^4 z^2 \le \frac{1}{8^9}. \qquad (3)$$

Do $(2)$ thì ở $(3)$ phải xảy ra đẳng thức. Đẳng thức $(3)$ xảy ra khi
$$\frac{x}{x+1} = \frac{y}{y+1} = \frac{z}{z+1} = \frac{1}{9} \iff x = y = z = \frac{1}{8}. \qquad (4)$$

Thử lại ta thấy $x = y = z = \dfrac{1}{8}$ thỏa mãn hệ PT $(1), (2)$ nên bộ số này là nghiệm của hệ phương trình đã cho.

*Nhận xét.* 1) Một số bạn chỉ nhận xét thấy nghiệm mà chưa chứng minh được đó là nghiệm duy nhất. Đa số các bạn không thử lại nghiệm. Một số bạn sử dụng BĐT Cô-si cho $n = 64$ số mà với $n$ quá lớn thì điều đó vượt ra ngoài chương trình toán THCS. 2) Nhiều bạn tại Phú Thọ, Vĩnh Phúc, Bắc Giang, Hải Dương, Thanh Hóa, Nghệ An, Thừa Thiên – Huế có lời giải đúng, phù hợp với chương trình. — *VŨ ĐÌNH HÒA*

### Bài T5/312

*Chứng minh rằng*
$$(a^3 + b^3 + c^3)\left(\frac{1}{a^3} + \frac{1}{b^3} + \frac{1}{c^3}\right) \ge \frac{3}{2}\left(\frac{b+c}{a} + \frac{c+a}{b} + \frac{a+b}{c}\right)$$
*trong đó $a, b, c$ là các số thực dương.*

**Lời giải.** Vì $a, b, c > 0$ nên ta có
$$(a + b)(a - b)^2 \ge 0 \iff (a + b)(a^2 - ab + b^2) - (a + b)ab \ge 0 \iff a^3 + b^3 \ge ab(a + b).$$
Tương tự, ta cũng có $b^3 + c^3 \ge bc(b + c)$ và $c^3 + a^3 \ge ca(c + a)$.

Vậy nên
$$2(a^3 + b^3 + c^3) \ge ab(a + b) + bc(b + c) + ca(c + a). \qquad (1)$$

Mặt khác, áp dụng bất đẳng thức giữa trung bình cộng và trung bình nhân cho ba số $\dfrac{1}{a^3}, \dfrac{1}{b^3}, \dfrac{1}{c^3}$ dương, ta thu được
$$\frac{1}{a^3} + \frac{1}{b^3} + \frac{1}{c^3} \ge \frac{3}{abc}. \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra
$$(a^3 + b^3 + c^3)\left(\frac{1}{a^3} + \frac{1}{b^3} + \frac{1}{c^3}\right) \ge \frac{3}{2}\left(\frac{b+c}{a} + \frac{c+a}{b} + \frac{a+b}{c}\right) \quad (\text{đpcm}).$$
Dấu đẳng thức xảy ra $\iff a = b = c$.

*Nhận xét.* Rất nhiều bạn học sinh tại Nghệ An, Hà Tây, Hà Tĩnh, Hải Dương, Hải Phòng, Thanh Hóa, Nam Định, Bắc Ninh, Vĩnh Phúc, Đồng Tháp, Phú Thọ, Hà Nội, TP. Hồ Chí Minh có lời giải tốt. — *NGUYỄN VĂN MẬU*

### Bài T6/312

*Chứng minh rằng*
$$(a + b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) + \frac{3(a - b)(b - c)(c - a)}{abc} \ge 9$$
*trong đó $a, b, c$ là độ dài ba cạnh của một tam giác.*

**Lời giải.** BĐT cần chứng minh tương đương với
$$\left(\frac{a}{b} + \frac{b}{a} - 2\right) + \left(\frac{b}{c} + \frac{c}{b} - 2\right) + \left(\frac{c}{a} + \frac{a}{c} - 2\right) + \frac{3(a - b)(b - c)(c - a)}{abc} \ge 0$$
$$\iff \frac{(a - b)^2}{ab} + \frac{(b - c)^2}{bc} + \frac{(c - a)^2}{ca} + \frac{3(a - b)(b - c)(c - a)}{abc} \ge 0$$
$$\iff c(a - b)^2 + a(b - c)^2 + b(c - a)^2 + 3(a - b)(b - c)(c - a) \ge 0. \qquad (*)$$

Từ hằng đẳng thức $x^3 + y^3 + z^3 - 3xyz = (x + y + z)(x^2 + y^2 + z^2 - xy - yz - xz)$ suy ra: Nếu $x + y + z = 0$ thì $x^3 + y^3 + z^3 = 3xyz$, từ đó
$$(a - b)^3 + (b - c)^3 + (c - a)^3 = 3(a - b)(b - c)(c - a).$$

Từ đó:
$$(*) \iff c(a - b)^2 + a(b - c)^2 + b(c - a)^2 + (a - b)^3 + (b - c)^3 + (c - a)^3 \ge 0$$
$$\iff (a - b)^2(c + a - b) + (b - c)^2(a + b - c) + (c - a)^2(b + c - a) \ge 0.$$

BĐT cuối đúng vì $a, b, c$ là ba cạnh của một tam giác. Vậy BĐT ban đầu đúng. Đẳng thức xảy ra khi và chỉ khi $a = b = c$.

*Nhận xét.* Nhiều bạn mắc sai lầm khi kết luận rằng $(a - b)(b - c)(c - a) \ge 0$, vì trong biểu thức ở vế trái, vai trò của $a, b, c$ không như nhau. Nhiều bạn tại Phú Thọ, Hải Dương, Hà Nam, Nam Định, Hưng Yên, Thanh Hóa, Nghệ An, Hà Tĩnh, Thừa Thiên – Huế, Bình Định có lời giải tốt. — *NGUYỄN XUÂN BÌNH*

### Bài T7/312

*Đường tròn nội tiếp tam giác $ABC$ tiếp xúc với các cạnh $BC, CA, AB$ tương ứng tại $D, E, F$. Gọi $H$ là hình chiếu của $D$ trên $EF$. Chứng minh rằng $\widehat{BHD} = \widehat{CHD}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/316/figures/t7-312-duong-tron-noi-tiep.svg' | relative_url }}" alt="Hình vẽ Bài T7/312: Đường tròn nội tiếp tam giác ABC tiếp xúc tại D, E, F">
  <figcaption>Hình vẽ lời giải Bài T7/312</figcaption>
</figure>

**Lời giải.** Hạ $BI \perp EF$, $CK \perp EF$ ta có $BI \parallel HD \parallel CK$. Theo định lí Ta-lét: $\dfrac{BD}{DC} = \dfrac{IH}{HK}$.

Theo tính chất tiếp tuyến: $BD = BF$, $CD = CE$. Nên
$$\frac{BF}{CE} = \frac{IH}{HK}. \qquad (1)$$

Mặt khác $\widehat{BFI} = \widehat{AFE} = \widehat{AEF} = \widehat{CEK}$. Suy ra $\triangle BIF \backsim \triangle CKE$. Từ đó
$$\frac{BI}{CK} = \frac{IF}{KE} = \frac{BF}{CE}. \qquad (2)$$

Từ $(1)$ và $(2)$: $\dfrac{BF}{CE} = \dfrac{IH}{HK} = \dfrac{IF}{EK} = \dfrac{BI}{CK}$. Cùng với $\widehat{BIH} = \widehat{CKH} = 90^\circ$ suy ra $\triangle BIH \backsim \triangle CKH$.

Ta có $\widehat{BHI} = \widehat{CHK}$. Mà $\widehat{DHI} = \widehat{DHK} = 90^\circ$. Vậy $\widehat{BHD} = \widehat{CHD}$.

*Nhận xét.* 1) Chứng minh trên không phụ thuộc vào hình vẽ. Một số bạn chia trường hợp xét khi $AB < AC$, $AB > AC$ là không cần thiết. 2) Nhiều bạn tại Phú Thọ, Vĩnh Phúc, Bắc Ninh, Hải Dương, Hải Phòng, Hà Nội, Hưng Yên, Hà Nam, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Ngãi, TP. HCM giải tốt bài này. — *VŨ KIM THỦY*

### Bài T8/312

*Cho $p_1, p_2, \dots, p_n$ và $q_1, q_2, \dots, q_m$ là $m + n$ số nguyên tố đôi một khác nhau với $p_i \ge n + 1$ ($i = 1, 2, \dots, n$), $q_j \ge m + 1$ ($j = 1, 2, \dots, m$). Đặt $P = p_1 p_2 \dots p_n$, $Q = q_1 q_2 \dots q_m$. Chứng minh rằng phương trình $P^s x + Q^t y = 1$ với các số nguyên dương $s, t$ có vô số nghiệm nguyên $(x_0, y_0)$ thỏa mãn $(P, x_0) = 1$ và $(Q, y_0) = 1$.*

**Lời giải** *(của bạn Đỗ Quốc Khánh, THPT chuyên Lê Quý Đôn, Đà Nẵng)*.

Ta có một kết quả quen thuộc là: Nếu $(a, b) = 1$ thì phương trình $ax + by = c$ có vô số nghiệm nguyên *(xem Bài giảng số học, NXBGD của các tác giả Đặng Hùng Thắng, Vũ Kim Thủy, Nguyễn Văn Ngọc)*.

Do $(P, Q) = 1$ nên phương trình $P^{s+1} x + Q^{t+1} y = 1 - P^s - Q^t$ có vô số nghiệm nguyên. Với mỗi nghiệm $(x_1, y_1)$, đặt $x_0 = Px_1 + 1$, $y_0 = Qy_1 + 1$. Ta có $(P, x_0) = 1$, $(Q, y_0) = 1$ và
$$P^s x_0 + Q^t y_0 = P^{s+1} x_1 + P^s + Q^{t+1} y_1 + Q^t = 1.$$
Do có vô số cặp số nguyên $(x_1, y_1)$ nên cũng có vô số cặp số nguyên $(x_0, y_0)$ mà $(P, x_0) = (Q, y_0) = 1$ thỏa mãn phương trình $P^s x + Q^t y = 1$.

*Nhận xét.* Nhiều bạn nhận xét rằng điều kiện $p_i \ge n + 1$ ($i = 1, 2, \dots, n$) và $q_s \ge m + 1$ ($s = 1, 2, \dots, m$) là không cần thiết. Bạn *Phạm Văn Hoàng* (11A, THPT chuyên Vĩnh Phúc) và *Nguyễn Đức Minh* (10A1, THPT Phan Bội Châu, Vinh, Nghệ An) đề xuất và giải đúng bài toán tổng quát sau đây: *Cho $a, b$ là hai số nguyên dương nguyên tố cùng nhau. Chứng minh rằng phương trình $ax + by = 1$ có vô số nghiệm nguyên $(x_0, y_0)$ thỏa mãn $(a, x_0) = (b, y_0) = 1$.* Đặc biệt lời giải của bạn Hoàng rất ngắn gọn. Ngoài ra các bạn ở Hà Nội, TP. Hồ Chí Minh, Bình Định, Đồng Nai có lời giải tốt. — *ĐẶNG HÙNG THẮNG*

### Bài T9/312

*Giải phương trình*
$$(16\cos^4 x + 3)^4 = 2048\cos x - 768. \qquad (1)$$

**Lời giải.**

**Cách 1** *(của bạn Nguyễn Việt Anh, 10A1 Toán, ĐHKHTN, ĐHQG Hà Nội)*.

Áp dụng bất đẳng thức Cô-si ta có:
$$(16\cos^4 x + 3)^4 + 768 = (16\cos^4 x + 1 + 1 + 1)^4 + 768 \ge \left(4\sqrt[4]{16\cos^4 x}\right)^4 + 768$$
$$= 4096\cos^4 x + 256 + 256 + 256 \ge 4\sqrt[4]{4096\cos^4 x \cdot 256 \cdot 256 \cdot 256} = 2048|\cos x| \ge 2048\cos x.$$

Dấu đẳng thức xảy ra:
$$\iff \begin{cases} 16\cos^4 x = 1 \\ 4096\cos^4 x = 256 \\ \cos x \ge 0 \end{cases} \iff \cos x = \frac{1}{2} \iff x = \pm\frac{\pi}{3} + k2\pi, \quad k \in \mathbb{Z}.$$

**Cách 2.** Đặt $u = 2\cos x$, $|u| \le 2$. Khi đó:
$$(1) \iff (u^4 + 3)^4 = 4^4(4u - 3) \iff u^4 + 3 = 4\sqrt[4]{4u - 3}, \quad \text{với } u \ge \frac{3}{4}.$$
Đặt $v = \sqrt[4]{4u - 3}$, $v \ge 0$, ta có hệ:
$$\begin{cases} u^4 + 3 = 4v & (2) \\ v^4 + 3 = 4u & (3) \end{cases}$$
Trừ từng vế $(2)$ và $(3)$, ta được: $u^4 - v^4 = 4(v - u)$ hay $(u - v)\big[(u + v)(u^2 + v^2) + 4\big] = 0$. Suy ra $u = v$. Thay $v = u$ vào $(2)$, ta có: $u^4 + 3 = 4u \iff (u - 1)^2(u^2 + 2u + 3) = 0 \iff u = 1$. Ta thấy $u = 1$ thỏa mãn các điều kiện ở trên. Do đó $\cos x = \dfrac{1}{2}$ hay $x = \pm\dfrac{\pi}{3} + k2\pi$, $k \in \mathbb{Z}$.

*Nhận xét.* 1) Hầu hết các bạn đã giải đúng bài này theo hai cách trên hoặc dùng đạo hàm. Dùng bất đẳng thức Cô-si, bạn *Bùi Văn Chiến* (trường THPT chuyên Hoàng Văn Thụ, Hòa Bình) đã giải bài toán tổng quát hơn: *Giải PT $(2^n\cos^n x + n - 1)^n = n^2 \cdot 2^{2n-1}\cos x - 2^{2n}(n - 1)$, trong đó $n \ge 2, n \in \mathbb{N}$.* 2) Nhiều bạn tại Hà Nội, Hải Phòng, Phú Thọ, Cần Thơ, Đồng Nai, Bắc Giang, Thanh Hóa, Nghệ An, Vĩnh Phúc có lời giải tốt. — *TRẦN HỮU NAM*

### Bài T10/312

*Chứng minh rằng:*
$$\frac{x_1^m}{x_2^n + x_3^n + \dots + x_n^n} + \frac{x_2^m}{x_1^n + x_3^n + \dots + x_n^n} + \dots + \frac{x_n^m}{x_1^n + x_2^n + \dots + x_{n-1}^n} \ge \frac{n}{n - 1}\sqrt[n]{\left(\frac{2003}{n}\right)^{m - n}}$$
*trong đó các số $m, n$ nguyên, $x_i$ ($i = 1, 2, \dots, n$) dương thỏa mãn điều kiện: $m \ge n > 1$ và $x_1^n + x_2^n + \dots + x_n^n \ge 2003$.*

**Lời giải.** Do vai trò đối xứng của $x_1, x_2, \dots, x_n$ trong bất đẳng thức (BĐT) trên, không mất tính tổng quát ta giả thiết $x_1 \le x_2 \le \dots \le x_n$.

Đặt $S = x_1^n + x_2^n + \dots + x_n^n$. Ta có
$$\frac{x_1^m}{S - x_1^n} \le \frac{x_2^m}{S - x_2^n} \le \dots \le \frac{x_n^m}{S - x_n^n}$$
và $S - x_1^n \ge S - x_2^n \ge \dots \ge S - x_n^n$, do đó theo BĐT Trê-bư-sep cho hai dãy đơn điệu ngược chiều:
$$\left(\frac{x_1^m}{S - x_1^n} + \frac{x_2^m}{S - x_2^n} + \dots + \frac{x_n^m}{S - x_n^n}\right)\big(S - x_1^n + S - x_2^n + \dots + S - x_n^n\big) \ge n(x_1^m + x_2^m + \dots + x_n^m).$$

Từ BĐT trên suy ra
$$\frac{x_1^m}{S - x_1^n} + \frac{x_2^m}{S - x_2^n} + \dots + \frac{x_n^m}{S - x_n^n} \ge \frac{n}{n - 1} \cdot \frac{x_1^m + x_2^m + \dots + x_n^m}{x_1^n + x_2^n + \dots + x_n^n}. \qquad (1)$$

Với $x > 0$, áp dụng BĐT Cô-si ta có $n \cdot x^m + (m - n) \ge m \cdot x^n$.

Thay $x = x_i\sqrt[n]{\dfrac{n}{S}}$, $i = 1, 2, \dots, n$ và cộng từng vế:
$$n\left(\sqrt[n]{\frac{n}{S}}\right)^m (x_1^m + x_2^m + \dots + x_n^m) + n(m - n) \ge m \cdot n.$$
Do đó $x_1^m + x_2^m + \dots + x_n^m \ge n\left(\sqrt[n]{\dfrac{S}{n}}\right)^m$.

Bởi vậy
$$\frac{x_1^m + x_2^m + \dots + x_n^m}{x_1^n + x_2^n + \dots + x_n^n} \ge \frac{n}{S}\left(\sqrt[n]{\frac{S}{n}}\right)^m = \left(\frac{S}{n}\right)^{\frac{m}{n} - 1} = \sqrt[n]{\left(\frac{S}{n}\right)^{m - n}} \ge \sqrt[n]{\left(\frac{2003}{n}\right)^{m - n}}. \qquad (2)$$

Từ $(1)$ và $(2)$ ta nhận được BĐT cần chứng minh. Dấu đẳng thức xảy ra khi và chỉ khi $x_1 = x_2 = \dots = x_n = \sqrt[n]{\dfrac{S}{n}} = \sqrt[n]{\dfrac{2003}{n}}$.

*Nhận xét.* Đây là bài toán BĐT cổ điển, hay, khá tinh tế. Tòa soạn nhận được lời giải của 94 bạn, hầu hết các bạn giải đúng. Một số bạn phải dùng BĐT hơi nặng nề như Bernoulli, Jensen của hàm lồi,... Các bạn tại Hải Dương, Hà Nội, Thanh Hóa, Thừa Thiên – Huế, Đồng Tháp, Đồng Nai có lời giải tốt. — *NGUYỄN MINH ĐỨC*

### Bài T11/312

*Chứng minh rằng trong tam giác $ABC$ có ba góc nhọn luôn có*
$$\frac{\cos A\cos B}{\sin 2C} + \frac{\cos B\cos C}{\sin 2A} + \frac{\cos C\cos A}{\sin 2B} \ge \frac{\sqrt{3}}{2}.$$

**Lời giải** *(của bạn Lê Vân Dung, 11A1, THPT chuyên Hùng Vương, Phú Thọ)*.

Ta có:
$$\left(\frac{\cos A\cos B}{\sin 2C} + \frac{\cos B\cos C}{\sin 2A} + \frac{\cos C\cos A}{\sin 2B}\right)^2$$
$$\ge 3\left(\frac{\cos A\cos^2 B\cos C}{\sin 2C\sin 2A} + \frac{\cos B\cos^2 C\cos A}{\sin 2A\sin 2B} + \frac{\cos C\cos^2 A\cos B}{\sin 2B\sin 2C}\right)$$
$$= \frac{3}{4}\left(\frac{\cos^2 B}{\sin C\sin A} + \frac{\cos^2 C}{\sin A\sin B} + \frac{\cos^2 A}{\sin B\sin C}\right)$$
$$= \frac{3}{4}\cdot\frac{(1 - \sin^2 B)\sin B + (1 - \sin^2 C)\sin C + (1 - \sin^2 A)\sin A}{\sin A\sin B\sin C}$$
$$= \frac{3}{4}\cdot\frac{(\sin A + \sin B + \sin C) - (\sin^3 A + \sin^3 B + \sin^3 C)}{\sin A\sin B\sin C}. \qquad (1)$$

Theo bài T9/299 – THTT 5/2002, thì:
$$\sin A + \sin B + \sin C \ge \sin^3 A + \sin^3 B + \sin^3 C + \sin A\sin B\sin C. \qquad (2)$$

Từ $(1), (2)$ với chú ý rằng $\triangle ABC$ nhọn, ta có:
$$\frac{\cos A\cos B}{\sin 2C} + \frac{\cos B\cos C}{\sin 2A} + \frac{\cos C\cos A}{\sin 2B} \ge \frac{\sqrt{3}}{2}.$$
Đẳng thức xảy ra $\iff \triangle ABC$ đều.

*Nhận xét.* 1) Bài toán này tương đối khó. Có bốn bạn giải sai. 2) Ngoài lời giải trên, một số bạn chứng minh bổ đề: $\triangle ABC$, $\forall M$ ta có $\dfrac{MA}{a} + \dfrac{MB}{b} + \dfrac{MC}{c} \ge \sqrt{3}$, sau đó áp dụng bổ đề trên cho $\triangle A'B'C'$ và điểm $H$, trong đó $A', B', C'$ là chân các đường cao hạ từ các đỉnh $A, B, C$ của $\triangle ABC$ và $H$ là trực tâm của tam giác đó. 3) Các bạn tại Nghệ An, Hải Dương, Vĩnh Phúc, Đà Nẵng, Nam Định, Hà Nội, TP. HCM, Đồng Tháp có lời giải tốt. — *NGUYỄN MINH HÀ*

### Bài T12/312

*Trong mặt phẳng đáy $(ABC)$ của hình chóp $SABC$ dựng các tam giác $A_1BC$, $B_1CA$, $C_1AB$ cùng hướng với $\triangle ABC$ và các tam giác $A_2BC$, $B_2CA$, $C_2AB$ ngược hướng với $\triangle ABC$ sao cho $\triangle A_1BC = \triangle A_2BC = \triangle SBC$, $\triangle B_1CA = \triangle B_2CA = \triangle SCA$, $\triangle C_1AB = \triangle C_2AB = \triangle SAB$. Chứng minh rằng $\dfrac{R_1}{R_2} = \dfrac{r}{r_S}$, trong đó $R_1, R_2$ lần lượt là bán kính đường tròn ngoại tiếp các tam giác $A_1B_1C_1$, $A_2B_2C_2$, còn $r$ và $r_S$ lần lượt là bán kính mặt cầu nội tiếp và mặt cầu bàng tiếp đối diện đỉnh $S$ của hình chóp $SABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/316/figures/t12-312-hinh-chop-sabc.svg' | relative_url }}" alt="Hình vẽ Bài T12/312: Hình chóp SABC với tâm mặt cầu nội tiếp I và bàng tiếp J">
  <figcaption>Hình vẽ lời giải Bài T12/312</figcaption>
</figure>

**Lời giải** *(theo bạn Hoàng Trọng Bắc, 11B1, THPT Lê Văn Hưu, Thiệu Hóa, Thanh Hóa và Phạm Thái Sơn, 12 Toán, THPT NK Hàn Thuyên, Bắc Ninh)*.

Gọi $I$ và $J$ lần lượt là tâm các mặt cầu nội tiếp và bàng tiếp góc tam diện đỉnh $S$ của hình chóp $SABC$. Giả sử hai mặt cầu $(I, r)$ và $(J, r_S)$ lần lượt tiếp xúc với các mặt phẳng chứa các mặt $SBC, SCA, SAB$ và $ABC$ tương ứng ở các điểm $\{A', B', C', D'\}$ và $\{A'', B'', C'', D''\}$ (hình vẽ).

- Mặt phẳng $(ABI)$ là mặt phân giác của nhị diện $\widehat{AB}(S, C)$ cạnh $AB$ của hình chóp $SABC$, đồng thời cũng dễ thấy rằng $(ABI)$ còn là mặt phẳng trung trực $\tau[SC_1]$ của đoạn thẳng $[SC_1]$. Phép đối xứng qua $\text{mp}(ABI)$ biến các điểm $A, B, S$ và $C'$ theo thứ tự thành $A, B, C_1$ và $D'$; do đó $SC' = C_1D'$. Chứng minh tương tự ta được:
$$SA' = D'A_1, \quad SB' = D'B_1, \quad SC' = D'C_1. \qquad (1)$$
Mặt khác, theo tính chất tiếp tuyến từ $S$ đến mặt cầu $(I)$ ta có:
$$SA' = SB' = SC'. \qquad (2)$$
Đối chiếu $(1)$ và $(2)$ ta được: $D'A_1 = D'B_1 = D'C_1$ và do đó, $D'$ là tâm đường tròn ngoại tiếp tam giác $A_1B_1C_1$. Vậy $D'A_1 = D'B_1 = D'C_1 = R_1$; suy ra
$$SC' = R_1. \qquad (3)$$

- Mặt phẳng $(ABJ)$ là mặt phân giác ngoài của nhị diện $\widehat{AB}(S, C)$ cạnh $AB$ (nhưng là mặt phân giác của nhị diện $\widehat{AB}(S, C_2)$, bù của nhị diện $\widehat{AB}(S, C)$) và cũng là mặt phẳng trung trực $\tau[SC_2]$ của đoạn thẳng $[SC_2]$. Chứng minh hoàn toàn tương tự như trên, phép đối xứng qua $\text{mp}(ABJ)$ biến $A, B, S, C''$ theo thứ tự thành $A, B, C_2, D''$; do đó $SC'' = D''C_2$. Tương tự ta được: $SA'' = D''A_2$, $SB'' = D''B_2$; đồng thời cũng lại có $SA'' = SB'' = SC''$. Và do đó, $D''$ là tâm đường tròn ngoại tiếp tam giác $A_2B_2C_2$, vì vậy $D''A_2 = D''B_2 = D''C_2 = R_2$. Suy ra
$$SC'' = R_2. \qquad (4)$$

- Phép vị tự $V\!\left(S, k = \dfrac{r_S}{r}\right)$ biến mặt cầu $(I, r)$ thành mặt cầu $(J, r_S)$, thành thử biến $C'$ thành $C''$ và do đó:
$$\frac{SC'}{SC''} = \frac{r}{r_S}. \qquad (5)$$

Cuối cùng, từ $(3), (4)$ và $(5)$ ta được hệ thức cần tìm:
$$\frac{R_1}{R_2} = \frac{r}{r_S}.$$

*Nhận xét.* 1) Chỉ có hai bạn nêu trên biết sử dụng đến phép biến hình trong không gian, lời giải gọn gàng và đẹp. 2) Khi vẽ hình cần lưu ý tính chất: $C_1$ và $C_2$ phải thẳng hàng với chân đường cao $H$ (hạ từ $S$) của hình chóp và sao cho đoạn $C_1C_2$ nhận giao điểm $K = AB \cap C_1C_2$ làm trung điểm ($K$ cũng là chân đường cao chung hạ từ $S$ của ba tam giác $SAB, C_1AB$ và $C_2AB$). 3) Bạn *Nguyễn Trường Thọ* (11A1, ĐHKHTN – ĐHQG Hà Nội) cũng có lời giải tương đối gọn gàng. — *NGUYỄN ĐĂNG PHẤT*

### Bài L1/312

*Một mạch điện như hình dưới. Hiệu điện thế giữa $M$ và $N$ là $u_{MN} = 200\sqrt{2}\sin 100\pi t\text{ (V)}$, tụ điện có điện dung $C = \dfrac{10^{-3}}{2\pi}\text{ F}$. $X$ là một đoạn mạch chứa hai trong ba phần tử cơ bản $R, L, C$ mắc nối tiếp nhau. Ampekế $A$ trỏ $I = 0{,}8\text{ A}$; công suất tiêu thụ của đoạn mạch $MN$ là $P = 96\text{ W}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/316/figures/l1-312-mach-dien-x.svg' | relative_url }}" alt="Hình vẽ Bài L1/312: Mạch điện xoay chiều A - M - C - P - X - N">
  <figcaption>Sơ đồ mạch điện Bài L1/312</figcaption>
</figure>

*a) Hãy xác định các phần tử chứa trong $X$ và độ lớn của chúng.*
*b) Viết biểu thức của $u_{PN}$.*

**Lời giải.**

**a)** $Z_C = 20\,\Omega$; công suất tiêu thụ của đoạn mạch $MN$ cũng chính là công suất tiêu thụ của đoạn mạch $X$; chứng tỏ $X$ chứa điện trở $R$:
$$R = \frac{P}{I^2} = 150\,(\Omega).$$
Mặt khác, ta có: $Z_{MN} = \dfrac{U}{I} = 250\,(\Omega)$, với $Z_{MN}^2 = R^2 + (Z - Z_C)^2$, trong đó $Z$ là điện kháng của phần tử thứ hai trong $X$. Từ đó: $Z = (20 \pm 200)\,(\Omega)$, nghĩa là $Z$ có thể có một trong hai trị số: $Z_1 = 200\,(\Omega)$ và $Z_2 = -180\,(\Omega)$.
- Nếu $Z = Z_1 = 200\,(\Omega)$ thì phần tử thứ hai là cuộn cảm, có độ tự cảm $L = \dfrac{Z_1}{\omega} = 0{,}701\text{ (H)}$ *(theo trị số $200/(100\pi) \approx 0{,}637\text{ H}$; bản in gốc ghi $0{,}701\text{ H}$)*.
- Còn nếu $Z = Z_2 = -180\,(\Omega)$ thì phần tử thứ hai là tụ điện có điện dung $C = \dfrac{1}{\omega |Z_2|} = 17{,}7\,\mu\text{F}$.

**b)**
- Với $Z = Z_1 = 200\,(\Omega)$, ta có $U_{PN} = I\sqrt{R^2 + Z_1^2} \approx 213\text{ (V)}$. Ta thấy $u_{MN}$ sớm pha hơn $i$ một góc $\varphi$ mà $\tan\varphi = \dfrac{Z_1 - Z_C}{R} \implies \varphi \approx 0{,}9273\text{ rad}$. Còn $u_{PN}$ sớm pha hơn $i$ một góc $\varphi_1$ mà $\tan\varphi_1 = \dfrac{Z_1}{R} \implies \varphi_1 \approx 0{,}9724\text{ rad} > \varphi$. Vậy $u_{PN}$ sớm pha hơn $u_{MN}$ một góc $\Delta\varphi_1 = \varphi_1 - \varphi = 0{,}0451\text{ rad}$. Từ đó ta có biểu thức:
$$u_{PN} = 213\sqrt{2}\sin(100\pi t + 0{,}0451)\text{ (V)}.$$
- Với $Z = Z_2 = -180\,\Omega$, lập luận và tính toán tương tự như trên, ta tìm được:
$$u_{PN} = 187\sqrt{2}\sin(100\pi t + 0{,}0512)\text{ (V)}.$$

*Nhận xét.* Nhiều bạn tại Bắc Ninh, Nam Định, Bình Định, Hải Dương, Thanh Hóa, Hải Phòng, Vĩnh Phúc, Nghệ An có lời giải đúng, viết tương đối đúng các chữ số có nghĩa. — *MAI ANH*

### Bài L2/312

*Trên trục chính của một thấu kính hội tụ mỏng có tiêu cự $f = 20\text{ cm}$, có một điểm sáng $S$ cách thấu kính $d = \dfrac{5}{4}f$. Bên kia thấu kính đặt một gương phẳng có mặt phản xạ hướng vào thấu kính sao cho khoảng cách $OA = L = 3f$ (như hình vẽ). Gương quay với vận tốc $\omega = 0{,}1\text{ (rad/s)}$ quanh trục nằm trong mặt phẳng của gương qua $A$ và vuông góc với trục chính của thấu kính.*

*Hãy tìm vận tốc của ảnh của điểm $S$ sau khi qua thấu kính, gương ở thời điểm góc giữa mặt phẳng của gương và trục chính của thấu kính là $\alpha = 60^\circ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/316/figures/l2-312-thau-kinh-guong.svg' | relative_url }}" alt="Hình vẽ Bài L2/312: Thấu kính hội tụ O, điểm sáng S và gương phẳng quay quanh A">
  <figcaption>Hình vẽ Bài L2/312</figcaption>
</figure>

**Lời giải.** Sơ đồ tạo ảnh: $S \xrightarrow[d,\; d']{TK} S_1 \xrightarrow{G} S_2$.

Ta có: $d = \dfrac{5f}{4} \implies d' = \dfrac{df}{d - f} = 100\text{ (cm)} > L = 3f = 60\text{ (cm)}$: $S_1$ trở thành vật ảo đối với gương $G$ và cách $A$ một khoảng $AS_1 = d' - OA = 40\text{ (cm)}$. Ảnh $S_2$ là ảnh thật, cách $A$ là $AS_2 = AS_1 = 40\text{ (cm)}$. Khi gương quay, $S_2$ chuyển động trên cung tròn tâm $A$ bán kính $40\text{ cm}$, và vectơ vận tốc $\vec{v}$ của $S_2$ luôn vuông góc với $AS_2$. Trong khoảng thời gian $\Delta t$, gương quay một góc $\Delta\alpha = \omega\Delta t$, còn $AS_2$ quay một góc $\Delta\beta = 2\Delta\alpha = 2\omega\Delta t$. Như vậy ảnh $S_2$ có vận tốc góc bằng $2\omega$, do đó vận tốc của $S_2$ bằng $v = 2\omega \cdot AS_2 = 8\text{ (cm/s)}$. Khi mặt phẳng gương hợp với trục chính của thấu kính một góc $\alpha = 60^\circ$, thì $\vec{v}$ hợp với trục chính một góc $90^\circ - (180^\circ - 2\alpha) = 2\alpha - 90^\circ = 30^\circ$.

*Nhận xét.* Các bạn tại Hà Tây, Nam Định, Nghệ An, Hòa Bình, Vĩnh Phúc, Bình Định, Bắc Ninh có lời giải đúng. — *MAI ANH*

---

### ĐÓN ĐỌC THTT SỐ 317 (11/2003)

- Hướng dẫn giải đề thi tuyển sinh lớp 10 trường THPT NK Trần Phú, Hải Phòng năm 2003
- Những sai lầm dễ mắc phải khi làm toán thi vào Đại học năm 2003 (tiếp theo)
- Tại sao phương trình bậc 5 không giải được (tiếp theo)
- Kết quả Cuộc thi giải Toán và Vật lí trên tạp chí Toán học và Tuổi trẻ năm học 2002–2003

*Các bạn nhớ đặt mua THTT quý IV tại các cơ sở Bưu điện.* — **THTT**
