---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 328)"
slug: "10-giai-bai-ky-truoc-328"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 332
month: "02"
year: 2005
magazine_pages: "16–23"
pages: "16–23"
lang: vi
permalink: /thtt/332/10-giai-bai-ky-truoc-328/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/332/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/328. (Lớp 6)

*Hãy so sánh hai số sau: $2^{3^{2^3}}$ và $3^{2^{3^2}}$.*

**Lời giải.** So sánh hai số mũ:

$$3^{2^3} = 3^8 = 9^4 > 8^4 = 2^{12} > 2^{10}$$

Từ đó

$$2^{3^{2^3}} > 2^{2^{10}} = 2^{2 \cdot 2^9} = 4^{2^9} > 3^{2^9} = 3^{2^{3^2}}$$

Suy ra $2^{3^{2^3}} > 3^{2^{3^2}}$.

*Nhận xét:* Nhiều bạn biến đổi nhầm $2^{3^{2^3}} = (2^3)^{2^3} = 8^{2^3}$, trong khi đúng phải là $2^{(3^{(2^3)})} = 2^{(3^8)}$. Các bạn giải đúng và gọn đến từ Vĩnh Phúc, Hà Tây, Hà Nội, Hải Phòng, Thanh Hóa, Nghệ An, Quảng Bình, Gia Lai. — *VIỆT HẢI*

## Bài T2/328. (Lớp 7)

*Tính tổng gồm $2004$ số hạng: $f\!\left(\dfrac{1}{2005}\right) + f\!\left(\dfrac{2}{2005}\right) + \dots + f\!\left(\dfrac{2004}{2005}\right)$, trong đó $f(x) = \dfrac{100^x}{100^x + 10}$.*

**Lời giải.** Trước hết chứng minh bổ đề: Nếu $a + b = 1$ thì $f(a) + f(b) = 1$. Thật vậy:

$$f(a) + f(b) = \frac{100^a}{100^a + 10} + \frac{100^b}{100^b + 10} = \frac{2 \cdot 100^{a+b} + 10(100^a + 100^b)}{100^{a+b} + 10(100^a + 100^b) + 100} = \frac{200 + 10(100^a + 100^b)}{200 + 10(100^a + 100^b)} = 1$$

Áp dụng bổ đề ghép $1002$ cặp $\left(\dfrac{k}{2005}, \dfrac{2005 - k}{2005}\right)$ ($k = 1, 2, \dots, 1002$), mỗi cặp có tổng bằng $1$. Cộng từng vế thu được:

$$f\!\left(\frac{1}{2005}\right) + f\!\left(\frac{2}{2005}\right) + \dots + f\!\left(\frac{2004}{2005}\right) = 1002$$

*Nhận xét:* Hầu hết các bạn tham gia đều chứng minh được bổ đề và cho lời giải đúng (Vĩnh Phúc, Gia Lai, TP Hồ Chí Minh, Đắk Lắk, Khánh Hòa, Nghệ An, Bắc Giang, Bắc Ninh, Hải Dương, Thái Bình, Phú Thọ, Thanh Hóa). — *NGUYỄN ANH DŨNG*

## Bài T3/328

*Giải phương trình nghiệm nguyên dương: $(n + 1)(2n + 1) = 10m^2$.*

**Lời giải.** Từ phương trình suy ra $n + 1$ chẵn, nên $n$ lẻ. Đặt $n = 2a + 1$ ($a \in \mathbb{N}$), phương trình trở thành $(2a + 2)(4a + 3) = 10m^2 \Leftrightarrow (a + 1)(4a + 3) = 5m^2$ (1).

Vì $4a + 3 = 4(a + 1) - 1$ nên $\gcd(a + 1, 4a + 3) = 1$. Từ (1) suy ra một trong hai hệ ($p, q \in \mathbb{N}^*$):

- Hệ (I): $\begin{cases} a + 1 = 5p^2 \\ 4a + 3 = q^2 \end{cases}$ — vô nghiệm vì số chính phương $q^2$ chia $4$ chỉ dư $0$ hoặc $1$.
- Hệ (II): $\begin{cases} a + 1 = q^2 \\ 4a + 3 = 5p^2 \end{cases}$ — suy ra $4q^2 - 1 = 5p^2$ (2), nên $p$ lẻ. Đặt $p = 2k + 1$ ($k \in \mathbb{N}$) thế vào (2) được $2(q^2 - 5k^2 - 5k) = 3$, vô lí.

Vậy phương trình đã cho không có nghiệm nguyên dương.

*Nhận xét:* Bạn Trịnh Hùng Linh (9C1, THCS Lê Thánh Tông, Thọ Xuân, Thanh Hóa) tổng quát hóa với phương trình $(n + 1)(2n + 1) = 2pm^2$ ($p$ nguyên tố dạng $4k + 1$). Các bạn giải tốt đến từ Phú Thọ, Vĩnh Phúc, Hải Dương, Hưng Yên, Nam Định, Thanh Hóa, Đắk Lắk, Bạc Liêu. — *NGUYỄN XUÂN BÌNH*

## Bài T4/328

*Tìm mọi số nguyên dương $n$ sao cho đa thức $P(x) = x^{4n} + x^{4(n-1)} + \dots + x^8 + x^4 + 1$ chia hết cho đa thức $Q(x) = x^{2n} + x^{2(n-1)} + \dots + x^4 + x^2 + 1$.*

**Lời giải.** *(Dựa theo lời giải của bạn Ngô Thị Bích Phượng, 9A, THCS Yên Lạc, Vĩnh Phúc).*

- Với $x = \pm 1$: $P(x) = Q(x) = n + 1$, nên $P(x) \;\vdots\; Q(x)$ với mọi $n \in \mathbb{Z}^+$.
- Với $x \ne \pm 1$:

$$\frac{P(x)}{Q(x)} = \frac{(x^4 - 1)P(x)}{(x^4 - 1)Q(x)} = \frac{x^{4(n+1)} - 1}{(x^{2(n+1)} - 1)(x^2 + 1)} = \frac{x^{2(n+1)} + 1}{x^2 + 1} = \frac{(x^2)^{n+1} - (-1)^{n+1} + (-1)^{n+1} + 1}{x^2 + 1}$$

Vì $(x^2)^{n+1} - (-1)^{n+1}$ luôn chia hết cho $x^2 - (-1) = x^2 + 1$, nên $P(x) \;\vdots\; Q(x) \Leftrightarrow (-1)^{n+1} + 1 = 0 \Leftrightarrow n + 1$ lẻ $\Leftrightarrow n$ chẵn.

Kết luận: $n = 2k$ ($k \in \mathbb{Z}^+$).

*Nhận xét:* Nhiều bạn giải bằng đồng dư thức hoặc phân tích nhân tử. Các bạn có lời giải tốt đến từ Vĩnh Phúc, Phú Thọ, Hà Tây, Nam Định, Quảng Trị, Hà Tĩnh, Đà Nẵng, Bạc Liêu. — *TRẦN HỮU NAM*

## Bài T5/328

*Tìm giá trị lớn nhất của biểu thức $T = \dfrac{a^2 + 1}{b^2 + 1} + \dfrac{b^2 + 1}{c^2 + 1} + \dfrac{c^2 + 1}{a^2 + 1}$, trong đó $a, b, c$ là các số thực không âm thỏa mãn $a + b + c = 1$.*

**Lời giải.** Do tính hoán vị vòng quanh, không mất tổng quát giả sử $a \ge b$ và $a \ge c$. Ta chứng minh:

$$\frac{b^2 + 1}{c^2 + 1} + \frac{c^2 + 1}{a^2 + 1} \le (b + c)^2 + 1 + \frac{1}{a^2 + 1} \qquad (1)$$

Thật vậy, (1) tương đương với $\dfrac{c^2}{a^2 + 1} \le \dfrac{(b + c)^2 c^2 + 2bc + 2c^2}{c^2 + 1}$, hiển nhiên đúng vì $a^2 + 1 \ge c^2 + 1 \Rightarrow \dfrac{c^2}{a^2 + 1} \le \dfrac{c^2}{c^2 + 1}$.

Từ (1) suy ra:

$$T \le a^2 + (b + c)^2 + \frac{1}{a^2 + 1} + 2 \qquad (2)$$

Ta chứng minh $a^2 + (b + c)^2 + \dfrac{1}{a^2 + 1} \le \dfrac{3}{2}$ (3). Thay $b + c = 1 - a$, biến đổi tương đương:

$$(3) \Leftrightarrow \frac{(1 - a)(1 - 3a - 4a^3)}{2(1 + a^2)} \le 0$$

Điều này đúng vì $\dfrac{1}{3} \le a \le 1 \Rightarrow 1 - 3a - 4a^3 < 0$. Từ (2) và (3) có $T \le \dfrac{7}{2}$. Đẳng thức xảy ra khi một trong ba số bằng $1$, hai số còn lại bằng $0$.

*Nhận xét:* Các bạn có lời giải tốt đến từ Quảng Trị, Vĩnh Phúc, Nam Định, Thanh Hóa, Khánh Hòa, Bạc Liêu, Hà Tây, Thái Bình, Bắc Ninh, Hà Nội. — *PHAN DOÃN THOẠI*

## Bài T6/328

*Cho tam giác $ABC$ có góc $A$ nhọn và $AC = 2AB$. Đường phân giác $AD$ cắt đường cao $BH$ tại $K$ ($D \in BC, H \in AC$). Đường thẳng $CK$ cắt $AB$ tại $E$. Chứng minh rằng $\triangle ABC$ vuông tại $B$ khi và chỉ khi diện tích hai tam giác $BDE$ và $HDE$ bằng nhau.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/332/figures/gbkt-t6-328.svg' | relative_url }}" alt="Hình vẽ Bài T6/328 — Tam giác ABC với phân giác AD và đường cao BH">
  <figcaption>Hình vẽ Bài T6/328</figcaption>
</figure>

**Lời giải.** Do $\widehat{A} < 90^\circ, \widehat{C} < 90^\circ$ và $AB < AC$ nên $K$ nằm trong $\triangle ABC$. Ta có $\dfrac{DB}{DC} = \dfrac{AB}{AC} = \dfrac{1}{2}$, suy ra $\dfrac{BD}{BC} = \dfrac{1}{3}$ và $\dfrac{CD}{CB} = \dfrac{2}{3}$.

1) **Giả sử $\triangle ABC$ vuông tại $B$:** Dễ thấy $\widehat{BAC} = 60^\circ$, nên $AH = \dfrac{1}{2}AB = \dfrac{1}{4}AC$ và $AH = \dfrac{1}{3}CH$. Theo định lí Mê-nê-la-uyt: $\dfrac{EA}{EB} \cdot \dfrac{DB}{DC} \cdot \dfrac{HC}{HA} = 1 \Rightarrow \dfrac{EA}{EB} = \dfrac{2}{3}$, do đó $\dfrac{BE}{BA} = \dfrac{3}{5}, \dfrac{EA}{AB} = \dfrac{2}{5}$. Tính tỉ số diện tích:

$$\frac{S_{EAH}}{S_{ABC}} = \frac{AE \cdot AH}{AB \cdot AC} = \frac{1}{10}, \qquad \frac{S_{DCH}}{S_{ABC}} = \frac{CD \cdot CH}{CB \cdot CA} = \frac{1}{2}$$

Suy ra $S_{EAH} + S_{DCH} = \dfrac{3}{5}S_{ABC} \Rightarrow S_{BEHD} = \dfrac{2}{5}S_{ABC}$. Mà $\dfrac{S_{BDE}}{S_{ABC}} = \dfrac{BD \cdot BE}{BC \cdot BA} = \dfrac{1}{5} = \dfrac{1}{2}S_{BEHD}$. Vậy $S_{BDE} = S_{HDE}$.

2) **Đảo lại, nếu $S_{BDE} = S_{HDE}$:** Từ $\dfrac{EA}{EB} \cdot \dfrac{DB}{DC} \cdot \dfrac{HC}{HA} = 1$ suy ra $\dfrac{EA}{EB} = \dfrac{2HA}{HC}$, nên $\dfrac{EA}{AB} = \dfrac{2AH}{AC + AH}$ và $\dfrac{EB}{AB} = \dfrac{AC - AH}{AC + AH}$. Từ $\dfrac{2S_{BDE} + S_{EAH} + S_{DCH}}{S_{ABC}} = 1$ ta được:

$$\frac{2(AC - AH)}{3(AC + AH)} + \frac{2AH^2}{(AC + AH)AC} + \frac{2(AC - AH)}{3AC} = 1 \Rightarrow AC^2 - 5AH \cdot AC + 4AH^2 = 0$$

Giải ra $AC = 4AH$ (loại $AC = AH$). Từ đó $AB^2 = \dfrac{AC^2}{4} = AC \cdot AH$, suy ra $\triangle ABC$ vuông tại $B$.

*Nhận xét:* Các bạn giải tốt đến từ Phú Thọ, Hà Nội, Nam Định, Thanh Hóa, Hà Tĩnh, Khánh Hòa, Đắk Lắk, Bạc Liêu. — *VŨ KIM THỦY*

## Bài T7/328

*Trên cạnh $AB$ của tam giác đều $ABC$ lấy điểm $N$, trên cạnh $AC$ lấy điểm $M$ sao cho $AN > NB$ và $AM > MC$. Đường thẳng $BM$ cắt $CN$ tại $H$. Gọi $P, Q$ lần lượt là trực tâm của $\triangle ABM$ và $\triangle ACN$. Chứng minh rằng $BN = CM$ khi và chỉ khi $HP = HQ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/332/figures/gbkt-t7-328.svg' | relative_url }}" alt="Hình vẽ Bài T7/328 — Tam giác đều ABC với trực tâm P, Q của ABM và ACN">
  <figcaption>Hình vẽ Bài T7/328</figcaption>
</figure>

**Lời giải.** *(Theo bạn Nguyễn Hồng Quảng, 9D, THCS Minh Tân, Kinh Môn, Hải Dương).*

Gọi $O$ là tâm tam giác đều $ABC$, $I = AP \cap BM$. Do $AP \perp BM$ nên

$$HP^2 + AB^2 = (HI^2 + PI^2) + (BI^2 + AI^2) = (HI^2 + AI^2) + (PI^2 + BI^2) = AH^2 + BP^2$$

Tương tự $HQ^2 + AC^2 = AH^2 + CQ^2$. Vì $AB = AC$, suy ra $HP = HQ \Leftrightarrow BP = CQ$ (2).

- Nếu $HP = HQ$ thì $BP = CQ$. Do $AB = AC$, $\widehat{ABP} = \widehat{ACQ} = 30^\circ$ (cùng phụ góc $60^\circ$) nên $\triangle ABP = \triangle ACQ$ (c.g.c) $\Rightarrow AP = AQ$. Suy ra $AO$ là trung trực của $PQ$; vì $HP = HQ$ nên $H \in AO$, dẫn đến $\widehat{MBC} = \widehat{NCB} \Rightarrow BN = CM$.
- Nếu $BN = CM$ thì $\widehat{MBC} = \widehat{NCB} \Rightarrow \widehat{ABM} = \widehat{ACN} \Rightarrow \widehat{BAP} = \widehat{CAQ}$. Kết hợp với $AB = AC$ và $\widehat{ABP} = \widehat{ACQ} = 30^\circ$ có $\triangle ABP = \triangle ACQ$ (g.c.g) $\Rightarrow BP = CQ \Rightarrow HP = HQ$.

*Nhận xét:* Các bạn có lời giải tốt đến từ Hà Nội, Hải Phòng, Nam Định, Thanh Hóa, Bạc Liêu. — *HỒ QUANG VINH*

## Bài T8/328

*Tìm số nguyên tố $p$ nhỏ nhất sao cho $\left[(3 + \sqrt{p})^{2n}\right] + 1$ chia hết cho $2^{n+1}$ với mỗi số tự nhiên $n$, trong đó $[x]$ là phần nguyên của $x$.*

**Lời giải.** *(Của bạn Tăng Văn Thuận, 10A2, khối PTCTT ĐH Vinh, Nghệ An).*

- Với $p = 2$, chọn $n = 2$: $\left[(3 + \sqrt{2})^4\right] + 1 = 378 \not\vdots 2^3$.
- Với $p = 3$, chọn $n = 1$: $\left[(3 + \sqrt{3})^2\right] + 1 = 23 \not\vdots 2^2$.
- Với $p = 5$: vì $(3 + \sqrt{5})^{2n} + (3 - \sqrt{5})^{2n} \in \mathbb{Z}$ và $0 < (3 - \sqrt{5})^{2n} < 1$, nên

$$\left[(3 + \sqrt{5})^{2n}\right] + 1 = (3 + \sqrt{5})^{2n} + (3 - \sqrt{5})^{2n} = (14 + 6\sqrt{5})^n + (14 - 6\sqrt{5})^n = 2^n\left[(7 + 3\sqrt{5})^n + (7 - 3\sqrt{5})^n\right]$$

Do $(7 + 3\sqrt{5})^n + (7 - 3\sqrt{5})^n$ luôn là số nguyên chẵn (dễ thấy bằng nhị thức Newton hoặc dãy truy hồi), suy ra biểu thức chia hết cho $2^{n+1}$ với mọi $n$. Vậy $p = 5$.

*Nhận xét:* Các bạn có lời giải tốt đến từ Hưng Yên, Quảng Trị, Nghệ An, Thanh Hóa, Hà Nam. — *ĐẶNG HÙNG THẮNG*

## Bài T9/328 *(bản in ghi nhầm T9/329)*

*Chứng minh rằng $\left(\dfrac{a}{b + c}\right)^k + \left(\dfrac{b}{c + a}\right)^k + \left(\dfrac{c}{a + b}\right)^k \ge \dfrac{3}{2^k}$ (1), trong đó $a, b, c, k > 0$ và $k \ge \dfrac{2}{3}$.*

**Lời giải.** Theo BĐT Cô-si cho ba số dương:

$$\frac{2}{3}(a + b + c) = \frac{2a + (b + c) + (b + c)}{3} \ge \sqrt[3]{2a(b + c)^2} \Rightarrow \left(\frac{a}{b + c}\right)^{2/3} \ge \frac{3}{\sqrt[3]{4}} \cdot \frac{a}{a + b + c}$$

Thiết lập hai bất đẳng thức tương tự rồi cộng lại, ta được (1) đúng với $k = \dfrac{2}{3}$ (lưu ý $\dfrac{3}{\sqrt[3]{4}} = \dfrac{3}{2^{2/3}}$).

Với $k > \dfrac{2}{3}$, đặt $m = \dfrac{3}{2}k > 1$. Áp dụng BĐT lũy thừa trung bình $\dfrac{x^m + y^m + z^m}{3} \ge \left(\dfrac{x + y + z}{3}\right)^m$ cho $x = \left(\dfrac{a}{b + c}\right)^{2/3}, y = \left(\dfrac{b}{c + a}\right)^{2/3}, z = \left(\dfrac{c}{a + b}\right)^{2/3}$, ta thu được (1) (đpcm).

*Nhận xét:* Có hơn 100 bạn gửi lời giải đúng cho bài toán này. — *NGUYỄN VĂN MẬU*

## Bài T10/328

*Tìm tất cả các số thực dương $a$ sao cho tồn tại số thực dương $k$ và hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $\dfrac{f(x) + f(y)}{2} \ge f\!\left(\dfrac{x + y}{2}\right) + k|x - y|^a$ (1) với mọi $x, y \in \mathbb{R}$.*

**Lời giải.** *(Của bạn Lương Xuân Bách, 12T, THPT chuyên Hưng Yên).*

Đặt $\alpha_n = k \cdot 2^{n(2 - a)}$ ($n \in \mathbb{N}$). Bằng quy nạp theo $n$, ta chứng minh:

$$\frac{f(x) + f(y)}{2} \ge f\!\left(\frac{x + y}{2}\right) + \alpha_n |x - y|^a \qquad \forall x, y \in \mathbb{R} \qquad (2)$$

Với $n = 0$, (2) chính là (1). Giả sử (2) đúng với $n = m$. Áp dụng (2) cho ba cặp $\left(\dfrac{x + y}{2}, y\right)$, $\left(x, \dfrac{x + y}{2}\right)$, và $\left(\dfrac{3x + y}{4}, \dfrac{x + 3y}{4}\right)$ rồi tổ hợp tuyến tính, ta nhận được hệ số mới là $4\alpha_m / 2^a = \alpha_{m+1}$. Vậy (2) đúng với mọi $n \in \mathbb{N}$.

- Nếu $a < 2$ thì $\lim_{n \to \infty} \alpha_n = +\infty$, cố định $x \ne y$ cho $n \to \infty$ suy ra vế phải $\to +\infty$, mâu thuẫn.
- Nếu $a \ge 2$: chọn $f(x) = |x|^a$ và $k = \dfrac{1}{2^a}$. Ta cần chứng minh $\dfrac{x^a + y^a}{2} \ge \left(\dfrac{x + y}{2}\right)^a + \left(\dfrac{x - y}{2}\right)^a$ với mọi $x \ge y \ge 0$. Đặt $u = \dfrac{x + y}{2} \ge v = \dfrac{x - y}{2} \ge 0$, xét $g(v) = (u + v)^a + (u - v)^a - 2(u^a + v^a)$ trên $[0, u]$. Ta có $g(0) = 0$ và $g'(v) = a\left[(u + v)^{a-1} - (u - v)^{a-1} - 2v^{a-1}\right] > 0$ (vì với $a \ge 2$: $2v^{a-1} \le (2v)^{a-1}$ và $\left(\dfrac{2v}{u+v}\right)^{a-1} + \left(\dfrac{u-v}{u+v}\right)^{a-1} < 1$). Do đó $g(v) \ge 0$, thỏa mãn (1).

Kết luận: $a \in [2, +\infty)$.

*Nhận xét:* Đây là mở rộng của bài thi USAMO 2000 (trường hợp $a = 1$). Các bạn có lời giải tốt đến từ Vĩnh Phúc, Đà Nẵng, Đồng Nai. — *NGUYỄN MINH ĐỨC*

## Bài T11/328

*Ba đường cao $AD, BE, CF$ của tam giác nhọn $ABC$ cắt nhau tại $H$ sao cho $AH > HD, BH > HE, CH > HF$. Chứng minh rằng $\tan^2 A + \tan^2 B + \tan^2 C > 6$.*

**Lời giải.** Trong tam giác nhọn $ABC$, $\tan A \tan B \tan C = \tan A + \tan B + \tan C \ge 3\sqrt[3]{\tan A \tan B \tan C} \Rightarrow \tan A \tan B \tan C \ge 3\sqrt{3}$ (1).

Mặt khác, theo BĐT Cô-si:

$$\tan^2 A + \tan^2 B + \tan^2 C \ge 3\sqrt[3]{(\tan A \tan B \tan C)^2} \ge 9 > 6$$

*(Giả thiết $AH > HD, BH > HE, CH > HF$ không cần thiết; thực tế ta chứng minh được BĐT mạnh hơn $\tan^2 A + \tan^2 B + \tan^2 C \ge 9$.)*

*Nhận xét:* Các bạn có lời giải tốt đến từ Bắc Giang, Đồng Nai, Quảng Trị, Vĩnh Long, Đà Nẵng, Đắk Lắk, Gia Lai. — *NGUYỄN MINH HÀ*

## Bài T12/328

*Cho $n$ điểm ($n$ lẻ, $n > 1$) $A_1, A_2, \dots, A_n$ phân biệt trong không gian (coi $A_{n+1} \equiv A_1, A_{n+2} \equiv A_2$). Chứng minh rằng:*

*1) $\sum_{i=1}^{n} \widehat{A_i A_{i+1} A_{i+2}} \ge \pi$ (i).*
*2) $\sum_{i=1}^{n} \widehat{A_i Q A_{i+1}} \le (n - 1)\pi$ (ii), với $Q$ tùy ý khác $A_1, \dots, A_n$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/332/figures/gbkt-t12-328.svg' | relative_url }}" alt="Hình vẽ Bài T12/328 — Đường gấp khúc không gian A1...An và chùm tia Oa1...Oa_{n+1}">
  <figcaption>Hình vẽ Bài T12/328</figcaption>
</figure>

**Lời giải.** *(Của Lê Bá Long, 11 Toán, THPT chuyên Hùng Vương, Việt Trì, Phú Thọ).*

Dùng hai mệnh đề hình học không gian: (Mệnh đề 1) Hai góc có các cạnh song song cùng hướng hoặc cùng ngược hướng thì bằng nhau; một cặp cùng hướng, một cặp ngược hướng thì bù nhau. (Mệnh đề 2) Với ba tia chung gốc $Ox, Oy, Oz$ bất kì: $\widehat{xOy} + \widehat{yOz} \ge \widehat{xOz}$ (dấu bằng khi ba tia đồng phẳng).

1) Từ một điểm $O$ bất kì, dựng các tia $Oa_1, Oa_3, \dots, Oa_n$ cùng hướng với $\overrightarrow{A_1A_2}, \overrightarrow{A_3A_4}, \dots, \overrightarrow{A_nA_1}$, và các tia $Oa_2, Oa_4, \dots, Oa_{n+1}$ ngược hướng với $\overrightarrow{A_2A_3}, \overrightarrow{A_4A_5}, \dots, \overrightarrow{A_1A_2}$. Theo Mệnh đề 1 và Mệnh đề 2:

$$\sum_{i=1}^{n} \widehat{A_i A_{i+1} A_{i+2}} = \sum_{i=1}^{n} \widehat{a_i O a_{i+1}} \ge \widehat{a_1 O a_{n+1}} = \pi$$

(vì $Oa_1$ và $Oa_{n+1}$ là hai tia đối nhau). Đẳng thức xảy ra khi các điểm $A_1, \dots, A_n$ đồng phẳng.

2) Theo Mệnh đề 2 tại mỗi đỉnh $A_{i+1}$: $\widehat{A_i A_{i+1} Q} + \widehat{Q A_{i+1} A_{i+2}} \ge \widehat{A_i A_{i+1} A_{i+2}}$. Trong $\triangle A_i Q A_{i+1}$ có $\widehat{A_i Q A_{i+1}} = \pi - (\widehat{A_i A_{i+1} Q} + \widehat{Q A_i A_{i+1}})$. Cộng theo $i = 1, \dots, n$ và dùng (i):

$$\sum_{i=1}^{n} \widehat{A_i Q A_{i+1}} \le n\pi - \sum_{i=1}^{n} \widehat{A_i A_{i+1} A_{i+2}} \le n\pi - \pi = (n - 1)\pi$$

*Nhận xét:* Các bạn có lời giải đúng đến từ Phú Thọ, Hưng Yên, Hải Dương, Đồng Nai. — *NGUYỄN ĐĂNG PHẤT*

## Bài L1/328

*Một vật dao động điều hòa dọc theo trục $Ox$ với biên độ $A = 5\text{ cm}$. Biết lúc $t = 0$ vật ở gốc tọa độ. Đến $t = 4\text{ s}$ vật đã đi được quãng đường $S = 55\text{ cm}$ và trở lại vị trí ban đầu nhưng chuyển động ngược chiều so với lúc đầu. Viết phương trình chuyển động của vật.*

**Lời giải.** Gọi vị trí cân bằng là $O'$; trong hệ $O'x$, tọa độ $O$ là $x'_0$ và $x' = A\sin(\omega t + \varphi)$. Vì $S = 55\text{ cm} = 11A = 8A + 3A$ nên trong $4\text{ s}$ vật thực hiện $2$ chu kì và thêm quãng đường $s_1 = 3A$.

- Nếu lúc đầu $v_0 > 0$: do lúc $t = 4\text{ s}$ vật quay lại $O$ theo chiều âm nên $s_1 = 2(A - x'_0) = 3A \Rightarrow x'_0 = -2{,}5\text{ cm}$. Lúc $t = 0$: $5\sin\varphi = -2{,}5$ với $v_0 > 0 \Rightarrow \varphi = -\dfrac{\pi}{6}$. Sau hơn $2$ chu kì: $4\omega - \dfrac{\pi}{6} = \dfrac{7\pi}{6} + 2k\pi$ với $k = 2 \Rightarrow \omega = \dfrac{4\pi}{3}$. Trong hệ $Ox$:

$$x = x' - x'_0 = 2{,}5 + 5\sin\!\left(\frac{4\pi}{3}t - \frac{\pi}{6}\right) \text{ (cm)}$$

- Nếu lúc đầu $v_0 < 0$: tương tự ta được

$$x = -2{,}5 + 5\sin\!\left(\frac{4\pi}{3}t + \frac{5\pi}{6}\right) \text{ (cm)}$$

*Nhận xét:* Bạn Đậu Ngọc Huy (12A, THPT Anh Sơn 1, Nghệ An) cùng nhiều bạn ở Vĩnh Phúc, Bắc Giang, Nghệ An, Tiền Giang, Phú Yên, Quảng Ngãi, Bình Định, Bắc Ninh có lời giải đúng. — *MAI ANH*

## Bài L2/328

*Tìm số chỉ của các ampe kế $A_1, A_2, A_3$ trong sơ đồ dưới, khi mắc $A$ và $B$ vào nguồn $U = 3{,}3\text{ V}$. Biết điện trở ampe kế rất nhỏ và $R = 3\text{ k}\Omega$; $R_1 = 1\text{ k}\Omega$; $R_2 = 2\text{ k}\Omega$; $R_3 = 4\text{ k}\Omega$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/332/figures/gbkt-l2-328.svg' | relative_url }}" alt="Hình vẽ Bài L2/328 — Mạch điện gồm 6 điện trở và 3 ampe kế A1, A2, A3">
  <figcaption>Sơ đồ mạch điện Bài L2/328</figcaption>
</figure>

**Lời giải.** Do điện trở ampe kế rất nhỏ, chập các điểm mắc ampe kế thành điểm chung $C$. Khi đó:

$$R_{AC} = 1\text{ k}\Omega, \qquad R_{CB} = \frac{4}{7}\text{ k}\Omega, \qquad R_{AB} = \frac{11}{7}\text{ k}\Omega$$

Dòng mạch chính: $I_{AB} = \dfrac{U}{R_{AB}} = 2{,}1\text{ mA}$, $U_{AC} = 2{,}1\text{ V}$, $U_{CB} = 1{,}2\text{ V}$. Dòng qua mỗi điện trở $R$ là $I_0 = 0{,}7\text{ mA}$, và qua $R_1, R_2, R_3$ lần lượt là $I_1 = 1{,}2\text{ mA}$, $I_2 = 0{,}6\text{ mA}$, $I_3 = 0{,}3\text{ mA}$.

Từ định luật nút suy ra số chỉ của các ampe kế $A_1, A_2, A_3$ lần lượt bằng $0{,}1\text{ mA}$; $0{,}2\text{ mA}$ và $0{,}3\text{ mA}$.

*Nhận xét:* Các bạn có lời giải và đáp số đúng đến từ Bắc Giang, Vĩnh Phúc, Nghệ An, Quảng Nam, Bắc Ninh, Hà Tây. — *MAI ANH*
