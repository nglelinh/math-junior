---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/226 – Bài T10/226 và L1/226 – L2/226)"
slug: "02-giai-bai-ky-truoc-226"
section: "Giải bài kì trước"
author: "Nhiều tác giả (Đặng Viễn, Tố Nguyên, Đặng Hùng Thắng, Vũ Kim Thủy, Nguyễn Văn Mậu, Nguyễn Đăng Phát, Mai Anh)"
issue: 230
month: "08"
year: 1996
magazine_pages: "2–7"
pages: "2–7"
lang: vi
permalink: /thtt/230/02-giai-bai-ky-truoc-226/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/230/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước — THTT Số 230">
</figure>

## Bài T1/226

**Đề bài:** Tìm số $\overline{abcd}$ trong hệ thập phân thỏa mãn:

1. Số $\overline{bc} \times 4$ tận cùng bằng $\overline{cd}$.
2. $\overline{abcd} - \overline{bc} \times 4$ là số chính phương.

**Lời giải.** Từ hai giả thiết, hiệu $\overline{abcd} - \overline{bc} \times 4$ vừa chia hết cho $100$ vừa là số chính phương, nên có dạng:

$$\overline{abcd} - \overline{bc} \times 4 = n^2 \times 100 \quad (n \in \mathbb{Z}^+).$$

Khai triển $\overline{abcd} = 1000a + 10\overline{bc} + d$, ta được:

$$1000a + 10\overline{bc} + d - 4\overline{bc} - 100n^2 = 0 \iff 100(n^2 - 10a) = 6\overline{bc} + d. \tag{1}$$

Vì $0 \le b, c, d \le 9$ và $\overline{abcd}$ là số có bốn chữ số (nếu $b=c=d=0$ thì $n^2 = 10a$ không thể thỏa với $1 \le a \le 9$), ta có:

$$0 < 6\overline{bc} + d \le 6 \cdot 99 + 9 = 603 < 610. \tag{2}$$

Kết hợp $(1)$ và $(2)$ suy ra:

$$0 < n^2 - 10a \le 6. \tag{3}$$

Với $1 \le a \le 9$ ($a \in \mathbb{N}$), kiểm tra các cặp $(a, n)$ thỏa mãn $(3)$ cho đúng 6 cặp: $(1, 4)$, $(2, 5)$, $(3, 6)$, $(6, 8)$, $(8, 9)$ — cụ thể với $(2, 5)$ ta có $6\overline{bc}+d = 500$, cho $\overline{bc}=82, d=8$ và $\overline{bc}=83, d=2$ (tức $2828$ và $2832$).

Các số tương ứng tìm được là: **$1996, 2828, 2832, 3996, 6664, 8164$**. Thử lại thấy cả 6 số đều thỏa mãn yêu cầu đề bài.

*Nhận xét (Đặng Viễn):* Có 84 bài gửi về và tất cả đều giải đúng. Nhiều bạn có lời giải tốt như Trần Anh Tuấn (Khánh Hòa), Bùi Đức Anh (Quảng Ninh), Trần Thanh Sơn (Ninh Bình), Nguyễn Việt Dũng (Hà Bắc), Vương Gia Vũ (Hà Nội), Đỗ Quốc Bảo (Nam Hà), Võ Thanh Việt (Bình Định), Trần Đức Sơn (Quảng Bình)...

## Bài T2/226

**Đề bài:** Giải phương trình nghiệm nguyên:

$$4y^2 = 2 + \sqrt{199 - x^2 - 2x}.$$

**Lời giải — Cách 1** *(của Nguyễn Thanh Tùng, lớp 8A1, Hồng Bàng, Hải Phòng)*

Điều kiện xác định: $199 - x^2 - 2x \ge 0 \iff -15 \le x \le 13$.

Viết lại phương trình dưới dạng:

$$4y^2 = 2 + \sqrt{200 - (x+1)^2}.$$

Do $y \in \mathbb{Z}$ và $0 \le \sqrt{200 - (x+1)^2} \le \sqrt{200}$, ta suy ra:

$$\frac{1}{2} \le y^2 \le \frac{2 + \sqrt{200}}{4} < 4 \implies y^2 \in \{1, 4\}.$$

- **Trường hợp $y^2 = 1$:** Ta có $4 = 2 + \sqrt{199 - x^2 - 2x} \iff 4 = 199 - x^2 - 2x \iff x^2 + 2x - 195 = 0 \iff (x-13)(x+15) = 0 \iff x = 13$ hoặc $x = -15$.
- **Trường hợp $y^2 = 4$:** Ta có $16 = 2 + \sqrt{199 - x^2 - 2x} \iff 196 = 199 - x^2 - 2x \iff x^2 + 2x - 3 = 0 \iff (x-1)(x+3) = 0 \iff x = 1$ hoặc $x = -3$.

Thử lại vào phương trình, ta được 8 nghiệm nguyên $(x, y)$:

$$(1, 2),\ (1, -2),\ (-3, 2),\ (-3, -2),\ (13, 1),\ (13, -1),\ (-15, 1),\ (-15, -1).$$

**Cách 2** *(của Phạm Văn Tiến, lớp 9A1, THCS bán công Đầm Dơi, Minh Hải)*

Viết $4y^2 = 2 + \sqrt{200 - (x+1)^2}$. Để phương trình có nghiệm nguyên thì $200 - (x+1)^2$ phải là số chính phương. Phân tích $200$ thành tổng hai bình phương:

$$200 = 10^2 + 10^2 = 2^2 + 14^2.$$

Do đó $(x+1)^2$ chỉ có thể nhận các giá trị $10^2$, $2^2$, hoặc $14^2$:

- Nếu $(x+1)^2 = 10^2 \Rightarrow 4y^2 = 2 + 10 \Rightarrow y^2 = 3$ (vô nghiệm nguyên).
- Nếu $(x+1)^2 = 2^2 \Rightarrow x \in \{1, -3\}$ và $4y^2 = 2 + 14 \Rightarrow y = \pm 2$.
- Nếu $(x+1)^2 = 14^2 \Rightarrow x \in \{13, -15\}$ và $4y^2 = 2 + 2 \Rightarrow y = \pm 1$.

Kết hợp lại thu được đúng 8 cặp nghiệm nguyên như trên.

*Nhận xét (Tố Nguyên):* Đa số bạn đọc giải theo cách 1; cách 2 còn có Lê Hoàng Đức Khánh (Quảng Ngãi) và Võ Thanh Việt (Bình Định). Đông đảo học sinh trên cả nước có lời giải tốt như Phạm Hải Trung, Nguyễn Việt Dũng (Hà Bắc), Đặng Việt Dũng (Vĩnh Phú), Nguyễn Thị Ngọc Anh (Yên Bái), Trần Tất Đạt (Hà Nội), Lương Sĩ Tùng (Thái Bình), Nguyễn Anh Tú (Nghệ An), Chung Nhân Phú, Phạm Minh Hùng (TP. HCM), Nguyễn Chí Thành (Vĩnh Long)...

## Bài T3/226

**Đề bài:** Tìm tất cả $a \in \mathbb{N}$ để phương trình

$$x^2 - a^2 x + a + 1 = 0$$

có nghiệm nguyên.

**Lời giải — Cách 1** *(của đa số bạn đọc)*

Điều kiện cần để phương trình có nghiệm nguyên là biệt thức $\Delta = a^4 - 4a - 4$ là số chính phương.

- Với $a = 0, 1$: $\Delta < 0$ (loại).
- Với $a = 2$: $\Delta = 4 = 2^2$, phương trình trở thành $x^2 - 4x + 3 = 0$ có nghiệm nguyên $x = 1, x = 3$ (thỏa mãn).
- Với $a \ge 3$: ta chứng minh $(a^2 - 1)^2 < \Delta < (a^2)^2$. Thật vậy:
  - $\Delta - (a^2 - 1)^2 = a^4 - 4a - 4 - (a^4 - 2a^2 + 1) = 2a^2 - 4a - 5 = 2a(a-2) - 5 > 0$ (vì $2a \ge 6$ và $a - 2 \ge 1$).
  - Rõ ràng $\Delta = a^4 - 4a - 4 < a^4 = (a^2)^2$.

Vì $\Delta$ bị kẹp giữa hai số chính phương liên tiếp nên không thể là số chính phương khi $a \ge 3$.

Kết luận: **$a = 2$** là giá trị duy nhất cần tìm.

**Cách 2** *(của Lê Bảo Toàn, lớp 9 Quy Nhơn và Vũ Văn Quý, lớp 9A Hải Hưng)*

Giả sử $x_1, x_2$ là hai nghiệm nguyên của phương trình. Theo định lí Vi-ét:

$$\begin{cases} x_1 + x_2 = a^2, \\ x_1 x_2 = a + 1. \end{cases} \tag{1}$$

Suy ra $(x_1 - 1)(x_2 - 1) = x_1 x_2 - (x_1 + x_2) + 1 = -(a^2 - a - 2)$.

Vì $a \in \mathbb{N}$ nên từ $(1)$ suy ra $x_1, x_2$ là các số nguyên dương, do đó $x_1 \ge 1, x_2 \ge 1$, kéo theo $(x_1 - 1)(x_2 - 1) \ge 0$, tức là:

$$a^2 - a - 2 \le 0 \implies 0 \le a \le 2.$$

Thử trực tiếp $a \in \{0, 1, 2\}$, chỉ có $a = 2$ thỏa mãn.

*Nhận xét (Đặng Hùng Thắng):* Rất nhiều bạn tham gia giải, chỉ có 6 bài sai. Các lời giải tốt tiêu biểu: Nguyễn Hà Duy (Hà Tây), Nguyễn Thị Minh Hoàng (Hà Bắc), Võ Chí Thành (Quảng Ngãi), Lê Hoàng Anh, Phạm Thế Anh (Hà Nội), Trần Đức Sơn (Quảng Bình), Phạm Thị Vân Giang (Minh Hải), Nguyễn Trung Kiên (Nam Hà), Nguyễn Văn Thành (Ninh Bình), Lê Thị Tâm (Nghệ An)...

## Bài T4/226

**Đề bài:** Trong các hình thang cân có chu vi $2p$, góc kề đáy lớn bằng $\alpha$ ($\alpha < 90^\circ$), dựng hình thang có diện tích lớn nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/230/figures/fig-01-t4-226.svg' | relative_url }}" alt="Hình thang cân ABCD có chu vi 2p và góc đáy alpha">
  <figcaption>Hình minh họa lời giải Bài T4/226</figcaption>
</figure>

**Lời giải vắn tắt.** Gọi $ABCD$ là hình thang cân ($AB \parallel CD$) có $AB = 2a$, $CD = 2b$, $BC = c$, và $O$ là trung điểm $CD$. Khi đó chu vi là $2p = 2a + 2b + 2c$, suy ra:

$$a + b + c = p.$$

Đường cao của hình thang là $h = c \sin\alpha$, do đó diện tích là:

$$S = (a + b) h = (a + b) c \sin\alpha.$$

Vì $\sin\alpha$ không đổi, $S$ lớn nhất khi và chỉ khi tích $(a+b)c$ lớn nhất. Do $a+b$ và $c$ là hai số dương có tổng không đổi bằng $p$, tích của chúng đạt giá trị lớn nhất khi và chỉ khi:

$$a + b = c = \frac{p}{2}.$$

Gọi $K$ là hình chiếu của $A$ xuống $CD$, ta dễ thấy $CK = a + b = c$.

**Cách dựng:** Dựng $\triangle BHC$ vuông tại $H$ có $\widehat{C} = \alpha$ và cạnh huyền $BC = \dfrac{p}{2}$. Vẽ đường tròn tâm $C$ bán kính $CB$ cắt tia $CH$ kéo dài tại $K$. Kẻ tia $Bx \parallel CK$ và tia $Ky \perp CK$ cắt nhau tại $A$. Từ đó lấy $D$ đối xứng với $C$ qua trung điểm $O$ của $KH$ (hoặc trên tia $CK$ sao cho $KD = HC$), ta được hình thang cân $ABCD$ cần dựng.

*Nhận xét (Vũ Kim Thủy):* Nhiều bạn giải khá dài do chưa chú ý giả thiết $p$ và $\alpha$ đã cho cố định. Các bạn giải tốt tiêu biểu từ nhiều tỉnh thành: Lâm Mạnh Trường (Cao Bằng), Vũ Tuấn Anh (Bắc Thái), Trần Hồng Quang (Hà Bắc), Trần Thị Thơ (Vĩnh Phú), Nguyễn Thanh Tùng (Hải Phòng), Đào Phương Bắc (Hà Nội), Đỗ Quốc Bảo (Nam Hà), Nguyễn Anh Tú (Nghệ An), Võ Chí Thành (Quảng Ngãi), Chung Nhân Phú (TP. HCM), Phạm Văn Tiến (Minh Hải)...

## Bài T5/226

**Đề bài:** Cho hình vuông $ABCD$, các điểm $M, N$ lần lượt trên cạnh $BC$ và $CD$ sao cho $\widehat{MAN} = 45^\circ$. Hãy tìm vị trí của $M, N$ để diện tích tam giác $CMN$ đạt giá trị lớn nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/230/figures/fig-02-t5-226.svg' | relative_url }}" alt="Hình vuông ABCD với góc MAN bằng 45 độ">
  <figcaption>Hình minh họa lời giải Bài T5/226</figcaption>
</figure>

**Lời giải.** Đặt $a$ là cạnh hình vuông $ABCD$. Trên tia đối của tia $DC$, lấy điểm $E$ sao cho $DE = BM$. Khi đó $\triangle ADE = \triangle ABM$ (c.g.c), suy ra $AE = AM$ và $\widehat{EAD} = \widehat{MAB}$.

Từ đó:

$$\widehat{EAN} = \widehat{EAD} + \widehat{DAN} = \widehat{MAB} + \widehat{DAN} = 90^\circ - \widehat{MAN} = 45^\circ = \widehat{MAN}.$$

Suy ra $\triangle EAN = \triangle MAN$ (c.g.c), do đó:

$$MN = EN = ED + DN = BM + DN = 2a - CM - CN. \tag{1}$$

Mặt khác, trong tam giác vuông $CMN$ ta có $MN = \sqrt{CM^2 + CN^2}$. Thay vào $(1)$ được:

$$2a = (CM + CN) + \sqrt{CM^2 + CN^2}. \tag{2}$$

Áp dụng bất đẳng thức Côsi: $CM + CN \ge 2\sqrt{CM \cdot CN}$ và $\sqrt{CM^2 + CN^2} \ge \sqrt{2 CM \cdot CN}$. Cả hai dấu bằng đều xảy ra khi và chỉ khi $CM = CN$. Từ $(2)$ suy ra:

$$2a \ge (2 + \sqrt{2})\sqrt{CM \cdot CN} \implies \sqrt{CM \cdot CN} \le \frac{2a}{2 + \sqrt{2}} \implies S_{CMN} = \frac{1}{2} CM \cdot CN \le \frac{1}{2}\left(\frac{2a}{2+\sqrt{2}}\right)^2.$$

Vậy $S_{CMN}$ lớn nhất khi và chỉ khi $CM = CN$, tương đương $DN = BM$, kéo theo $\triangle AND = \triangle ABM$ (c.g.c), hay $\widehat{BAM} = \widehat{DAN} = 22^\circ 30'$.

Kết luận: Vị trí của $M, N$ để $S_{CMN}$ lớn nhất là khi $\widehat{BAM} = 22^\circ 30'$ (và $\widehat{DAN} = 22^\circ 30'$).

*Nhận xét (Đặng Viễn):* Có 98 bài gửi giải, trong đó 12 bài mắc sai lầm phổ biến: cho rằng nếu $f(x) \le g(x)$ và $f(x_0) = g(x_0)$ thì $f(x_0)$ là giá trị lớn nhất của $f(x)$ (phản ví dụ: $x^2 \le 2x^2$ với dấu bằng tại $x = 0$, nhưng $0$ lại là giá trị nhỏ nhất của $x^2$). Các bạn giải tốt: Lê Hoàng Đức Khánh (Quảng Ngãi), Nguyễn Chí Thành (Vĩnh Long), Nguyễn Văn Quang (Thanh Hóa), Trần Tất Đạt (Hà Nội), Nguyễn Huy Cường (Nghệ An).

## Bài T6/226

**Đề bài:** Chứng minh rằng với mọi số tự nhiên $n \ge 2$, ta có:

$$\sum_{k=0}^{n-1} C_{2n+1}^{2(n-k)} \cdot C_{n-k}^{1}$$

chia hết cho $4^{n-1}$.

**Lời giải** *(của đa số bạn đọc)*. Ta biến đổi tổng đã cho (đặt $j = n - k$, rồi đổi lại tên chỉ số thành $k$):

$$\sum_{k=0}^{n-1} C_{2n+1}^{2(n-k)} \cdot C_{n-k}^{1} = \sum_{k=0}^{n-1} (n-k) C_{2n+1}^{2(n-k)} = \sum_{k=1}^{n} k C_{2n+1}^{2k}.$$

Nhận xét rằng với mỗi $k$ ($1 \le k \le n$):

$$k C_{2n+1}^{2k} = \frac{k (2n+1)!}{(2k)! (2n - 2k + 1)!} = \frac{2n+1}{2} \cdot \frac{(2n)!}{(2k-1)! (2n - 2k + 1)!} = \frac{2n+1}{2} C_{2n}^{2k-1}.$$

Mặt khác, theo khai triển nhị thức Newton:

$$(1+1)^{2n} - (1-1)^{2n} = 2 \sum_{k=1}^{n} C_{2n}^{2k-1} = 4^n \implies \sum_{k=1}^{n} C_{2n}^{2k-1} = \frac{1}{2} \cdot 4^n.$$

Do đó:

$$\sum_{k=0}^{n-1} C_{2n+1}^{2(n-k)} \cdot C_{n-k}^{1} = \frac{2n+1}{2} \cdot \frac{1}{2} \cdot 4^n = (2n+1) 4^{n-1}. \tag{*}$$

Từ $(*)$ suy ra ngay điều phải chứng minh.

*Nhận xét (Nguyễn Văn Mậu):* Đa số các bạn chứng minh được đẳng thức $(*)$. Nhiều bạn có lời giải tốt đến từ TP. HCM (Lê Quang Mẫn), Hà Nội (Vũ Tất Thắng, Nguyễn Quốc Thắng, Trần Nguyên Ngọc...), Nam Hà, Hà Tây, Hải Hưng, Thanh Hóa (Đinh Trường Sơn, Nguyễn Văn Quang...), Nghệ An, Quảng Bình, Thừa Thiên – Huế, Bình Định, Khánh Hòa...

## Bài T7/226

**Đề bài:** Cho phương trình $x^{13} - x^6 + 3x^4 - 3x^2 + 1 = 0$.

a) Chứng minh rằng phương trình có đúng một nghiệm thực.

b) Đặt $x_1 = 1$ và $x_{n+1} = \left(x_n^{-7/3} + 1\right)^{-3/13}$ với mọi $n \in \mathbb{N}^*$. Chứng minh rằng dãy $(x_n)$ có giới hạn và khi đặt $x_0 = -\lim x_n$ thì $x_0$ là nghiệm thực nói trên.

c) Dùng máy tính bỏ túi hãy tính gần đúng nghiệm thực nói trên đến hai chữ số thập phân.

**Lời giải.** Đặt $f(x) = x^{13} - x^6 + 3x^4 - 3x^2 + 1$.

a) Xét các khoảng giá trị của $x$:

- Nếu $x \ge 1$: $f(x) = (x^{13} - x^6) + 3(x^4 - x^2) + 1 \ge 1 > 0$.
- Nếu $x \in [0, 1)$: $f(x) = x^{13} - (x^2 - 1)^3 > 0$ (vì $x^2 - 1 < 0$).
- Nếu $x < 0$: ta có đạo hàm $f'(x) = 13x^{12} - 6x^5 + 12x^3 - 6x = 13x^{12} - 6x(x^2 - 1)^2 > 0$ với mọi $x < 0$.

Do đó $f(x)$ đồng biến nghiêm ngặt trên $(-\infty, 0)$. Vì $f(-1) = -1 < 0$ và $f(0) = 1 > 0$ nên $f(x) = 0$ có duy nhất một nghiệm thực, và nghiệm đó thuộc khoảng $(-1, 0)$.

b) Xét hàm $g(x) = \left(x^{-7/3} + 1\right)^{-3/13}$ trên $(0, +\infty)$. Ta có $x_1 = 1$ và $x_{n+1} = g(x_n)$.

Vì hàm lũy thừa $t^\alpha$ ($t > 0$) nghịch biến khi $\alpha < 0$, nên hàm hợp $g(x)$ là hàm đồng biến trên $(0, +\infty)$. Mặt khác $x_2 = 2^{-3/13} < 1 = x_1$, suy ra bằng quy nạp $x_3 = g(x_2) < g(x_1) = x_2$, ... Do vậy dãy $(x_n)$ giảm và bị chặn dưới bởi $0$, nên hội tụ tới một giới hạn $a = \lim x_n \ge 0$ (và dễ thấy $a > 0$).

Chuyển qua giới hạn trong hệ thức $x_{n+1} = g(x_n)$, ta được:

$$a^{-13/3} = a^{-7/3} + 1 \iff 1 = \left(a^{-7/3} + 1\right) a^{13/3} = a^2 + a^{13/3} \iff (1 - a^2)^3 = a^{13}.$$

Đặt $x_0 = -a$, ta có $(1 - x_0^2)^3 = -x_0^{13} \iff x_0^{13} - (x_0^2 - 1)^3 = 0 \iff f(x_0) = 0$.

c) Tính trực tiếp giá trị hàm $f$:

$$f(-0{,}80) \approx -0{,}0083, \qquad f(-0{,}79) \approx 0{,}0064, \qquad f(-0{,}78) \approx 0{,}020\dots$$

Vậy nghiệm thực gần đúng là $x \approx -0{,}79$.

*Nhận xét (Đặng Hùng Thắng):* Các bạn giải tốt tiêu biểu: Trần Nguyên Ngọc (Hà Nội), Lê Quang Mẫn (TP. HCM), Trần Hữu Lực, Trần Đức Thuận (Quảng Bình), Trần Nam Dũng, Nguyễn Thái Thọ (Nghệ An), Phan Anh Huy (Đà Nẵng), Hồ Lợi Thuận, Nguyễn Đăng Triển (Đồng Tháp), Đoàn Xuân Vinh, Cao Thế Anh (Huế)...

## Bài T8/226

**Đề bài:** Cho $a, b, c, d, e, f$ là 6 số thực thỏa mãn $ab + bc + cd + de + ef = 1$. Chứng minh rằng:

$$a^2 + b^2 + c^2 + d^2 + e^2 + f^2 \ge \frac{1}{2\cos\dfrac{\pi}{7}}.$$

**Lời giải** *(của đa số bạn đọc)*. Với mọi số dương $\alpha_i > 0$ ($i = 1, 2, 3, 4, 5$), theo bất đẳng thức Côsi ta có:

$$\begin{aligned}
\alpha_1 a^2 + \frac{1}{\alpha_1} b^2 &\ge 2ab, \\
\alpha_2 b^2 + \frac{1}{\alpha_2} c^2 &\ge 2bc, \\
\alpha_3 c^2 + \frac{1}{\alpha_3} d^2 &\ge 2cd, \\
\alpha_4 d^2 + \frac{1}{\alpha_4} e^2 &\ge 2de, \\
\alpha_5 e^2 + \frac{1}{\alpha_5} f^2 &\ge 2ef.
\end{aligned}$$

Cộng vế theo vế năm bất đẳng thức trên, ta thu được:

$$\alpha_1 a^2 + \left(\frac{1}{\alpha_1} + \alpha_2\right)b^2 + \left(\frac{1}{\alpha_2} + \alpha_3\right)c^2 + \left(\frac{1}{\alpha_3} + \alpha_4\right)d^2 + \left(\frac{1}{\alpha_4} + \alpha_5\right)e^2 + \frac{1}{\alpha_5} f^2 \ge 2(ab+bc+cd+de+ef) = 2. \tag{1}$$

Chọn các hằng số dương:

$$\alpha_i = \frac{\sin\dfrac{(i+1)\pi}{7}}{\sin\dfrac{i\pi}{7}}, \quad i = 1, 2, 3, 4, 5.$$

Sử dụng công thức $\sin(i-1)\theta + \sin(i+1)\theta = 2\cos\theta \sin(i\theta)$ với $\theta = \dfrac{\pi}{7}$ và $\sin\dfrac{6\pi}{7} = \sin\dfrac{\pi}{7}$, ta dễ dàng kiểm tra được:

$$\alpha_1 = \frac{1}{\alpha_1} + \alpha_2 = \frac{1}{\alpha_2} + \alpha_3 = \frac{1}{\alpha_3} + \alpha_4 = \frac{1}{\alpha_4} + \alpha_5 = \frac{1}{\alpha_5} = 2\cos\frac{\pi}{7}. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra ngay bất đẳng thức cần chứng minh.

*Lời giải tốt (Nguyễn Văn Mậu):* Đào Mạnh Thắng (Vĩnh Phú), Lê Quang Mẫn (TP. HCM), Nguyễn Anh Hoa (Nam Hà), Nguyễn Quốc Thắng, Trần Nguyên Ngọc (Hà Nội), Đinh Trường Sơn (Thanh Hóa).

## Bài T9/226

**Đề bài:** Gọi $G$ là trọng tâm mặt $ABC$ của tứ diện $ABCD$ và $M$ là một điểm bất kì thuộc miền tam giác $ABC$. Đường thẳng qua $M$ song song với $DG$ cắt các mặt phẳng $(DBC), (DCA), (DAB)$ lần lượt tại $A', B', C'$. Chứng minh rằng:

$$DA' + DB' + DC' \ge 3GM. \tag{*}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/230/figures/fig-03-t9-226.svg' | relative_url }}" alt="Tứ diện ABCD với trọng tâm G và đường thẳng qua M song song DG">
  <figcaption>Hình minh họa lời giải Bài T9/226</figcaption>
</figure>

**Lời giải.** Giả sử $M \ne G$ và đường thẳng $GM$ không song song với cạnh nào của đáy $ABC$. Gọi $A_1, B_1, C_1$ lần lượt là giao điểm của đường thẳng $GM$ với các đường thẳng $BC, CA, AB$. Khi đó $A', B', C'$ chính là giao điểm của các đường thẳng $DA_1, DB_1, DC_1$ với đường thẳng qua $M$ song song với $DG$.

Vì $G$ và $M$ đều nằm trong tam giác $ABC$ và $MA' \parallel GD$ nên ta có:

$$\overrightarrow{MA'} = \frac{MA'}{GD}\overrightarrow{GD} = \frac{MA_1}{GA_1}\overrightarrow{GD} = \frac{S_{\triangle MBC}}{S_{\triangle GBC}}\overrightarrow{GD} = 3\frac{S_{\triangle MBC}}{S_{\triangle ABC}}\overrightarrow{GD}. \tag{1}$$

Tương tự:

$$\overrightarrow{MB'} = \frac{MB'}{GD}\overrightarrow{GD} = 3\frac{S_{\triangle MCA}}{S_{\triangle ABC}}\overrightarrow{GD}, \tag{2}$$

$$\overrightarrow{MC'} = \frac{MC'}{GD}\overrightarrow{GD} = 3\frac{S_{\triangle MAB}}{S_{\triangle ABC}}\overrightarrow{GD}. \tag{3}$$

Cộng vế theo vế $(1), (2), (3)$ và lưu ý $S_{\triangle MBC} + S_{\triangle MCA} + S_{\triangle MAB} = S_{\triangle ABC}$, ta được:

$$\overrightarrow{MA'} + \overrightarrow{MB'} + \overrightarrow{MC'} = 3\overrightarrow{GD}. \tag{4}$$

Chuyển sang gốc $D$ bằng $\overrightarrow{MA'} = \overrightarrow{DA'} - \overrightarrow{DM}$ và $\overrightarrow{GD} = \overrightarrow{GM} - \overrightarrow{DM}$, ta suy ra:

$$\overrightarrow{DA'} + \overrightarrow{DB'} + \overrightarrow{DC'} = 3\overrightarrow{GM}. \tag{5}$$

Lấy độ dài hai vế của $(5)$ và áp dụng bất đẳng thức tam giác cho vectơ, ta thu được bất đẳng thức $(*)$. Dấu đẳng thức xảy ra khi và chỉ khi $M \equiv G$ (khi đó $A' \equiv B' \equiv C' \equiv D$).

*Nhận xét (Nguyễn Đăng Phát):*
1. Bất đẳng thức $(*)$ còn đúng với mọi điểm $M$ thuộc mặt phẳng $(ABC)$: chỉ cần thay độ dài thông thường và diện tích thông thường bởi độ dài đại số và diện tích đại số, ta vẫn có $S(\overline{MBC}) + S(\overline{MCA}) + S(\overline{MAB}) = S(\overline{ABC})$, suy ra $(4)$, $(5)$ và $(*)$.
2. Hai bạn Nguyễn Thành Phương (Thái Bình) và Phạm Anh Đức (Hải Hưng) đề xuất bài toán tổng quát cho hình chóp $n$-giác $S.A_1A_2\dots A_n$: $\sum_{i=1}^n SA'_i \ge nGM$.
3. Các bạn giải tốt khác đến từ Hà Nội, Hà Tây, Hải Hưng, Thái Bình, Thanh Hóa, Nghệ An, Quảng Bình, Thừa Thiên – Huế.

## Bài T10/226

**Đề bài:** Gọi $h_a, h_b, h_c$ và $l_a, l_b, l_c$ lần lượt là độ dài các đường cao và các đường phân giác trong ứng với ba cạnh $a, b, c$ của tam giác $ABC$ có bán kính đường tròn nội tiếp $r$ và ngoại tiếp $R$. Chứng minh rằng:

$$\frac{h_a}{l_a} + \frac{h_b}{l_b} + \frac{h_c}{l_c} \ge 3\sqrt[3]{\frac{2r}{R}}.$$

**Lời giải.** Sử dụng công thức tính độ dài đường cao và phân giác theo nửa chu vi $p = \dfrac{a+b+c}{2}$:

$$h_a = \frac{2}{a}\sqrt{p(p-a)(p-b)(p-c)}, \qquad l_a = \frac{2\sqrt{bc}}{b+c}\sqrt{p(p-a)}.$$

Suy ra:

$$\frac{h_a}{l_a} = \frac{b+c}{a\sqrt{bc}}\sqrt{(p-b)(p-c)},$$

và tương tự cho $\dfrac{h_b}{l_b}, \dfrac{h_c}{l_c}$. Áp dụng bất đẳng thức Côsi cho ba số dương:

$$\frac{h_a}{l_a} + \frac{h_b}{l_b} + \frac{h_c}{l_c} \ge 3\sqrt[3]{\frac{(b+c)(c+a)(a+b)(p-a)(p-b)(p-c)}{a^2b^2c^2}}.$$

Lại có $(b+c)(c+a)(a+b) \ge 2\sqrt{bc}\cdot 2\sqrt{ca}\cdot 2\sqrt{ab} = 8abc$ và $(p-a)(p-b)(p-c) = \dfrac{S^2}{p}$, với $S = pr = \dfrac{abc}{4R}$. Do đó:

$$\frac{h_a}{l_a} + \frac{h_b}{l_b} + \frac{h_c}{l_c} \ge 3\sqrt[3]{\frac{8S^2}{pabc}} = 3\sqrt[3]{\frac{2r}{R}}.$$

Dấu đẳng thức xảy ra khi và chỉ khi $a = b = c$, tức là tam giác $ABC$ đều.

*Nhận xét (Nguyễn Đăng Phát):*
1. Có thể giải bằng lượng giác thông qua $r = 4R\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}$, hoặc dùng đẳng thức $\dfrac{h_a}{l_a} = \cos\dfrac{B-C}{2}$ để viết vế trái thành $\cos\dfrac{B-C}{2} + \cos\dfrac{C-A}{2} + \cos\dfrac{A-B}{2}$.
2. Một số bạn phát hiện đúng rằng từng tỉ số $\dfrac{h_i}{l_i} \ge \sqrt{\dfrac{2r}{R}}$, nhưng từ đó suy ra $\sqrt{\dfrac{2r}{R}} \ge \sqrt[3]{\dfrac{2r}{R}}$ là **sai**, vì $R \ge 2r \implies \dfrac{2r}{R} \le 1 \implies \sqrt{\dfrac{2r}{R}} \le \sqrt[3]{\dfrac{2r}{R}}$.

## Bài L1/226

**Đề bài:** Một quả cầu khối lượng $m$ chuyển động trên đường thẳng nằm ngang với vận tốc $v$ đến va chạm xuyên tâm vào quả cầu khối lượng $M$ đang chuyển động cùng chiều với vận tốc $v/3$. Sau va chạm quả cầu $m$ chuyển động với vận tốc $v/2$. Bỏ qua ma sát. Chứng tỏ rằng sau va chạm hai quả cầu tiếp tục chuyển động theo hướng cũ và tìm điều kiện để va chạm xảy ra.

**Hướng dẫn giải.** Giả sử sau va chạm quả cầu $m$ bật ngược lại. Áp dụng định luật bảo toàn động lượng, vận tốc $u$ của $M$ sau va chạm là:

$$u = \frac{9m + 2M}{6M}v.$$

Xét tổng động năng $T_1$ trước va chạm và $T_2$ sau va chạm, điều kiện vật lí $T_2 \le T_1$ dẫn đến $1 + \dfrac{9m}{M} \le 0$ (vô lí). Vậy sau va chạm cả hai quả cầu đều tiếp tục chuyển động theo chiều cũ.

Áp dụng lại định luật bảo toàn động lượng cho trường hợp cùng chiều, ta được:

$$u = \frac{3m + 2M}{6M}v.$$

Để va chạm xảy ra hợp lí, cần có $u \ge \dfrac{v}{2}$ (quả cầu $m$ không xuyên qua $M$) và $T_1 \ge T_2$ (không tăng động năng). Giải hai bất đẳng thức này thu được điều kiện:

$$\frac{M}{3} \le m \le \frac{5M}{3}.$$

*Nhận xét (Mai Anh):* Các em có lời giải đúng: Lê Quang Thành (Quảng Trị), Phạm Thanh Giang (Hải Hưng), Nguyễn Thành Hưng (Quảng Ngãi), Phan Duy Hùng (Quảng Bình).

## Bài L2/226

**Đề bài:** $S, M, N, P$ là các đỉnh của một tứ diện đều có tâm mặt cầu ngoại tiếp là $O$. Dòng điện cường độ $I$ chạy theo đường $MSPM$ (Hình 1) gây ra tại $O$ cảm ứng từ $B_0$. Xác định cảm ứng từ $\vec{B}$ do một dòng điện cường độ $I$ chạy theo đường gấp khúc $MSPNM$ gây ra tại $O$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/230/figures/fig-04-l2-226-h1h2.svg' | relative_url }}" alt="Tứ diện đều SMNP với dòng điện chạy theo MSPM và MSPNM">
  <figcaption>Hình 1 và Hình 2 — Bài L2/226</figcaption>
</figure>

**Hướng dẫn giải.** Coi từ trường do dòng điện $I$ chạy theo mạch $MSPNM$ gây ra là sự chồng chất của hai từ trường: $\vec{B}_0$ do dòng điện $I$ chạy theo $MSPM$ và $\vec{B}_1$ do dòng điện $I$ chạy theo $MPNM$ (hai đoạn dòng ngược chiều trên $MP$ và $PM$ triệt tiêu nhau).

Theo tính đối xứng của tứ diện đều, $\vec{B}_0$ hướng theo $\overrightarrow{ON}$ và $\vec{B}_1$ hướng theo $\overrightarrow{OS}$ (Hình 3), đồng thời $B_0 = B_1$.

Gọi $K$ là trung điểm của $MP$, dễ thấy $ON \perp SK$ và $OS \perp KN$. Xét thiết diện $SKN$ (Hình 4):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/230/figures/fig-05-l2-226-h3h4.svg' | relative_url }}" alt="Phân tích vectơ cảm ứng từ trong mặt phẳng SKN">
  <figcaption>Hình 3 và Hình 4 — Phân tích trong mặt phẳng SKN</figcaption>
</figure>

Ta có $KS = KN = \dfrac{a\sqrt{3}}{2}$ và $OS = ON$. Do đó vectơ tổng $\vec{B} = \vec{B}_0 + \vec{B}_1$ có phương đường trung trực $KOL$ của $SN$, hướng từ $O$ đến $L$ (trung điểm $SN$) và có độ lớn:

$$B = 2 B_0 \cos\widehat{BOB_0} = \frac{2B_0}{\sqrt{3}}.$$

*Nhận xét (Mai Anh):* Các em có lời giải đúng: Lê Xuân Quyền, Hàn Văn Thắng (Thanh Hóa), Phan Duy Hùng (Quảng Bình).
