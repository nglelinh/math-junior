---
layout: thtt_article
title: "Giải bài kỳ trước (Số 550)"
slug: "06-giai-bai-ky-truoc-550"
section: "Giải bài kỳ trước"
author: "Ban Biên tập THTT"
issue: 554
month: 8
year: 2023
magazine_pages: "22–30"
pages: "22–30"
lang: vi
permalink: /thtt/554/06-giai-bai-ky-truoc-550/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/550

**Đề bài.** Tìm các số nguyên dương $a, b$ thỏa mãn $a^b + b^a = 2020$.

**Lời giải.** Nếu cả $a$ và $b$ đều chẵn thì $a^b$ và $b^a$ cùng chẵn; nếu một số chẵn, một số lẻ thì $a^b + b^a$ lẻ (mâu thuẫn vì $2020$ chẵn). Vậy $a$ và $b$ cùng tính chẵn lẻ.

- **Trường hợp 1:** $a = 1$. Khi đó $1 + b = 2020 \implies b = 2019$. Tương tự, nếu $b = 1 \implies a = 2019$.
- **Trường hợp 2:** $a \ge 2$ và $b \ge 2$. Không mất tính tổng quát giả sử $2 \le a \le b$.
  - Nếu $a, b$ cùng lẻ thì $a \ge 3,\; b \ge 3$. Với $a = 3$: $3^b + b^3 = 2020$. Thử $b = 3, 5, 7$ ta thấy $3^5 + 5^3 = 368 < 2020$ còn $3^7 + 7^3 = 2530 > 2020$, vô nghiệm. Với $a \ge 5 \implies b \ge 5 \implies a^b + b^a \ge 5^5 + 5^5 = 6250 > 2020$, vô nghiệm.
  - Nếu $a, b$ cùng chẵn thì $a \ge 2,\; b \ge 2$. Khi đó $a^b$ và $b^a$ đều chia hết cho $4$, nhưng $2020 = 4 \cdot 505$ không chia hết cho $8$. Nếu $a \ge 4$ và $b \ge 4$ thì $a^b, b^a$ đều chia hết cho $8$ (loại). Vậy $a = 2$. Khi đó $2^b + b^2 = 2020$. Vì $b$ chẵn, thử $b = 10 \implies 2^{10} + 10^2 = 1124 < 2020$, còn $b = 12 \implies 2^{12} + 12^2 > 4096 > 2020$, vô nghiệm.

Vậy các cặp số nguyên dương thỏa mãn là $(a; b) \in \{(1; 2019),\; (2019; 1)\}$.

*Người phụ trách: Nguyễn Việt Hải*

## Bài T2/550

**Đề bài.** Cho các số thực dương $a, b, c, d$ thỏa mãn $a + b + c + d = 16$. Chứng minh rằng:

$$
6\sqrt[3]{2} < \sqrt[3]{a + b + c} + \sqrt[3]{b + c + d} + \sqrt[3]{c + d + a} + \sqrt[3]{d + a + b} < 8\sqrt[3]{2}.
$$

**Lời giải.** Đặt $S = \sqrt[3]{a + b + c} + \sqrt[3]{b + c + d} + \sqrt[3]{c + d + a} + \sqrt[3]{d + a + b}$.

- **Chứng minh vế phải:** Áp dụng bất đẳng thức AM–GM cho ba số dương:

$$
\sqrt[3]{(a + b + c) \cdot 12 \cdot 12} \le \dfrac{(a + b + c) + 12 + 12}{3}.
$$

Cộng bốn bất đẳng thức tương tự lại:

$$
\sqrt[3]{144}\, S \le \dfrac{3(a + b + c + d) + 96}{3} = 16 + 32 = 48 \implies S \le \dfrac{48}{\sqrt[3]{144} } = 4\sqrt[3]{12}.
$$

Vì $4\sqrt[3]{12} < 8\sqrt[3]{2}$ (do $64 \cdot 12 = 768 < 512 \cdot 2 = 1024$), suy ra $S < 8\sqrt[3]{2}$.

- **Chứng minh vế trái:** Với $x, y > 0$, ta có $(x + y)^3 = x^3 + y^3 + 3xy(x + y) > x^3 + y^3 \implies \sqrt[3]{x + y} < \sqrt[3]{x} + \sqrt[3]{y}$ và mặt khác với $x \in (0; 16)$, $\dfrac{x}{16} < 1 \implies \sqrt[3]{\dfrac{x}{16} } > \dfrac{x}{16}$.

Áp dụng cho $x \in \{a+b+c,\; b+c+d,\; c+d+a,\; d+a+b\}$, ta có:

$$
\sum_{\text{cyc} } \sqrt[3]{\dfrac{a + b + c}{16} } > \sum_{\text{cyc} } \dfrac{a + b + c}{16} = \dfrac{3(a + b + c + d)}{16} = 3.
$$

Suy ra $S > 3\sqrt[3]{16} = 6\sqrt[3]{2}$. (Đpcm)

*Người phụ trách: Vũ Đình Hòa*

## Bài T3/550

**Đề bài.** Giả sử số có chín chữ số $\overline{abcdefghi}$ có một ước nguyên tố $P > 199998$. Chứng minh rằng phương trình $ax^2 + \overline{bcde}\,x + \overline{fghi} = 0$ không có nghiệm hữu tỉ.

**Lời giải.** Giả sử phương trình $ax^2 + Bx + C = 0$ (với $B = \overline{bcde},\; C = \overline{fghi}$) có nghiệm hữu tỉ. Khi đó biệt thức $\Delta = B^2 - 4aC$ phải là số chính phương: $\Delta = k^2$ ($k \in \mathbb{N}$).

Ta có $\overline{abcdefghi} = a \cdot 10^8 + B \cdot 10^4 + C \;\vdots\; P$.

Xét đẳng thức:

$$
4a(a \cdot 10^8 + B \cdot 10^4 + C) = (2a \cdot 10^4 + B)^2 - (B^2 - 4aC) = (2a \cdot 10^4 + B)^2 - k^2.
$$

Do vế trái chia hết cho $P$, suy ra $(2a \cdot 10^4 + B - k)(2a \cdot 10^4 + B + k) \;\vdots\; P$. Vì $P$ nguyên tố nên ít nhất một trong hai thừa số chia hết cho $P$.

Tuy nhiên, do $1 \le a \le 9$ và $0 \le B \le 9999$, ta có:

$$
0 \le k = \sqrt{B^2 - 4aC} \le B \le 9999,
$$

nên $0 < 2a \cdot 10^4 + B - k \le 2a \cdot 10^4 + B + k \le 2 \cdot 9 \cdot 10^4 + 2 \cdot 9999 = 199998 < P$.

Do đó không có thừa số nào chia hết cho $P$, mâu thuẫn. Vậy phương trình không có nghiệm hữu tỉ.

*Người phụ trách: Phạm Thị Bạch Ngọc*

## Bài T4/550

**Đề bài.** Cho hình chữ nhật $ABCD$ có $AB < BC$. Qua $B$ kẻ đường thẳng vuông góc với $AC$, trên đường thẳng này lấy điểm $E$ sao cho $BE = AC$. Tính số đo góc $\widehat{EDC}$.

**Lời giải.** Có hai vị trí điểm $E$ thỏa mãn đề bài (nằm về hai phía khác nhau so với đường thẳng $AC$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-06-1.svg' | relative_url }}" alt="Hai trường hợp vị trí điểm E trong bài T4/550">
  <figcaption>Hai trường hợp của điểm $E$: (a) $E$ và $D$ cùng phía đối với $AC$; (b) $E$ và $D$ khác phía đối với $AC$.</figcaption>
</figure>

Gọi $O$ là giao điểm hai đường chéo $AC$ và $BD$. Vì $ABCD$ là hình chữ nhật nên $BD = AC = BE$ và $\widehat{BDC} = \widehat{ACD}$.

- **Trường hợp 1:** $E$ và $D$ nằm cùng phía đối với $AC$. Ta có $BE \perp AC$ nên $\widehat{EBC} = 90^\circ - \widehat{ACB} = \widehat{BAC} = \widehat{BDC}$.
  Xét tam giác cân $BDE$ ($BD = BE$), tính góc ở đỉnh: $\widehat{DBE} = 90^\circ - \widehat{DBC} - \widehat{EBC} = 90^\circ - \widehat{DBC} - \widehat{BDC} = 0^\circ$? Thực chất $\widehat{EBD} = \widehat{EBC} - \widehat{DBC} = \widehat{BAC} - \widehat{BCA}$? Ta tính trực tiếp bằng phép quay: quay đoạn $CA$ quanh tâm $B$ hoặc dựng hình vuông. Cụ thể, trong trường hợp 1, $\widehat{DBE} = 90^\circ - 2\widehat{BDC}$ nên $\widehat{BDE} = \dfrac{180^\circ - \widehat{DBE} }{2} = 45^\circ + \widehat{BDC}$ (khi $E$ ở nửa mặt phẳng chứa $D$ bờ $BD$), suy ra $\widehat{EDC} = \widehat{BDE} + \widehat{BDC}$? Kiểm tra lại từ hình vẽ:
  - Khi $E$ và $D$ khác phía đối với $BC$ (hình a): $\widehat{EBD} = 90^\circ + 2\widehat{ABD} - 90^\circ$? Dễ nhất là dùng đường tròn hoặc tam giác bằng nhau: dựng $BM \perp BD$ sao cho $BM = BD$ (tức $M$ ảnh của $D$ qua phép quay $90^\circ$ quanh $B$). Khi $BE \perp AC$ và $BE = AC = BD$:
    - Trong hình (a) ($E$ nằm phía ngoài đoạn $AD$ về phía $D$): $\widehat{EBD} = 90^\circ - 2\widehat{CBD} = 90^\circ - (90^\circ - \widehat{BDC}) - \widehat{CBD}$... Chính xác hơn: $\widehat{ABD} = \widehat{BAC}$, nên góc giữa $BD$ và $AC$ là $\widehat{BOC} = 2\widehat{BAC}$. Vì $BE \perp AC$, góc giữa $BE$ và $BD$ là $|90^\circ - 2\widehat{BAC}|$ hoặc $90^\circ + 2\widehat{BAC}$? Không: trong $\triangle ABC$ vuông tại $B$, gọi $\alpha = \widehat{BAC}$. Khi đó $\widehat{ABD} = \alpha$, $\widehat{BDC} = \alpha$, $\widehat{CBD} = 90^\circ - \alpha$.
    - Do $BE \perp AC$:
      - Tia $BE$ đi về phía $D$ tạo với tia $BC$ góc $\widehat{EBC} = \alpha$, nên $\widehat{EBD} = \widehat{CBD} - \widehat{EBC} = 90^\circ - 2\alpha$ (nếu $\alpha < 45^\circ$; ở đây $AB < BC \implies \alpha > 45^\circ$, nên tia $BE$ nằm ngoài góc $\widehat{CBD}$, tạo với $BD$ góc $\widehat{EBD} = 2\alpha - 90^\circ$). Khi đó trong $\triangle BDE$ cân tại $B$, $\widehat{BDE} = \dfrac{180^\circ - (2\alpha - 90^\circ)}{2} = 135^\circ - \alpha$. Do tia $BD$ nằm giữa $DE$ và $DC$, ta có $\widehat{EDC} = \widehat{BDE} + \widehat{BDC} = (135^\circ - \alpha) + \alpha = 135^\circ$.
      - Tia $BE$ đi về phía ngược lại: $\widehat{EBD} = 180^\circ - (2\alpha - 90^\circ) = 270^\circ - 2\alpha$ (góc lớn hơn $90^\circ$ nếu $\alpha < 90^\circ$, tức góc nhọn/tù $\widehat{EBD} = 90^\circ - (180^\circ - 2\alpha)$? Chính xác: $BE'$ là tia đối của $BE$, nên $\widehat{E'BD} = 180^\circ - (2\alpha - 90^\circ) = 270^\circ - 2\alpha$. Trong $\triangle BDE'$ cân tại $B$, $\widehat{BDE'} = \dfrac{180^\circ - (270^\circ - 2\alpha)}{2} = \alpha - 45^\circ$. Do $DE'$ nằm giữa $DB$ và $DC$, suy ra $\widehat{E'DC} = \widehat{BDC} - \widehat{BDE'} = \alpha - (\alpha - 45^\circ) = 45^\circ$.

Vậy $\widehat{EDC} = 135^\circ$ hoặc $\widehat{EDC} = 45^\circ$.

*Người phụ trách: Nguyễn Thanh Hồng*

## Bài T5/550

**Đề bài.** Cho hai số thực dương $a, b$ thỏa mãn $\dfrac{4}{a^2} + \dfrac{1}{b^2} = \dfrac{5}{4}$. Tìm giá trị nhỏ nhất của biểu thức $P = 4a + b$.

**Lời giải.** Áp dụng bất đẳng thức AM–GM cho ba số dương:

$$
a + a + \dfrac{8}{a^2} \ge 3\sqrt[3]{8} = 6 \implies 2a + \dfrac{8}{a^2} \ge 6 \implies 4a + \dfrac{16}{a^2} \ge 12.
$$

Tương tự:

$$
\dfrac{b}{2} + \dfrac{b}{2} + \dfrac{4}{b^2} \ge 3\sqrt[3]{1} = 3 \implies b + \dfrac{4}{b^2} \ge 3.
$$

Cộng hai bất đẳng thức trên vế theo vế:

$$
(4a + b) + 4\left(\dfrac{4}{a^2} + \dfrac{1}{b^2}\right) \ge 15 \implies 4a + b + 4 \cdot \dfrac{5}{4} \ge 15 \implies 4a + b \ge 10.
$$

Dấu bằng xảy ra khi và chỉ khi $a = 2$ và $b = 2$ (thỏa mãn điều kiện đề bài). Vậy $\min P = 10$ khi $a = b = 2$.

*Người phụ trách: Nguyễn Anh Dũng*

## Bài T6/550

**Đề bài.** Giải phương trình $x^4 - x^3 - 4x^2 + 3x + 2 = 0$.

**Lời giải.** Dễ thấy mọi nghiệm thực của phương trình đều thỏa mãn $|x| \le 2$ (hoặc đặt $x = 2\cos t$ với $t \in [0; \pi]$). Thay $x = 2\cos t$ vào phương trình:

$$
16\cos^4 t - 8\cos^3 t - 16\cos^2 t + 6\cos t + 2 = 0.
$$

Sử dụng các công thức $\cos 4t = 8\cos^4 t - 8\cos^2 t + 1$ và $\cos 3t = 4\cos^3 t - 3\cos t$, phương trình trở thành:

$$
2\cos 4t - 2\cos 3t = 0 \iff \cos 4t = \cos 3t \iff \left[\begin{aligned} 4t &= 3t + k2\pi \\ 4t &= -3t + k2\pi \end{aligned}\right. \iff \left[\begin{aligned} t &= k2\pi \\ t &= \dfrac{k2\pi}{7} \end{aligned}\right. \quad (k \in \mathbb{Z}).
$$

Với $t \in [0; \pi]$, ta thu được bốn giá trị $t \in \left\{0,\; \dfrac{2\pi}{7},\; \dfrac{4\pi}{7},\; \dfrac{6\pi}{7}\right\}$, ứng với bốn nghiệm thực phân biệt của phương trình bậc bốn:

$$
S = \left\{2,\; 2\cos\dfrac{2\pi}{7},\; 2\cos\dfrac{4\pi}{7},\; 2\cos\dfrac{6\pi}{7}\right\}.
$$

*Nhận xét:* Nhiều bạn giải đúng; ghi nhận các bạn đến từ Vĩnh Long, Quảng Bình, Thừa Thiên Huế, Vĩnh Phúc.

*Người phụ trách: Trần Hữu Nam*

## Bài T7/550

**Đề bài.** Cho hàm số $f(x) = x^2 + m$. Tìm $m$ để phương trình $f(f(x)) = x$ có bốn nghiệm $x_1, x_2, x_3, x_4$ sao cho biểu thức

$$
Q(x) = x_1^2 + x_2^2 + x_3^2 + x_4^2 - x_1 x_2 x_3 x_4
$$

đạt giá trị lớn nhất.

**Lời giải.** *(Của bạn Nguyễn Tuấn Kiệt và nhiều bạn khác)*

Vì $f(x) = x^2 + m$ nên $f(f(x)) = (f(x))^2 + m = (x^2 + m)^2 + m$. Phương trình $f(f(x)) = x$ trở thành:

$$
(x^2 + m)^2 + m = x \iff (x^2 + m)^2 - x^2 + x^2 + m - x = 0
$$

$$
\iff (x^2 + m + x)(x^2 + m - x) + (x^2 + m - x) = 0 \iff (x^2 + m - x)(x^2 + m + x + 1) = 0
$$

$$
\iff \left[\begin{aligned} x^2 - x + m &= 0 \quad (1) \\ x^2 + x + 1 + m &= 0 \quad (2). \end{aligned}\right.
$$

Để phương trình $f(f(x)) = x$ có bốn nghiệm thực thì cả hai phương trình $(1)$ và $(2)$ đều phải có hai nghiệm thực, tức là:

$$
\begin{cases} \Delta_1 = 1 - 4m \ge 0 \\ \Delta_2 = 1 - 4(1 + m) \ge 0 \end{cases} \iff \begin{cases} m \le \dfrac{1}{4} \\ m \le -\dfrac{3}{4} \end{cases} \iff m \le -\dfrac{3}{4} \quad (*).
$$

Giả sử $x_1, x_2$ là nghiệm của $(1)$, $x_3, x_4$ là nghiệm của $(2)$. Với điều kiện $(*)$ ta có:

$$
Q = x_1^2 + x_2^2 + x_3^2 + x_4^2 - x_1 x_2 x_3 x_4 = (x_1 + x_2)^2 - 2x_1 x_2 + (x_3 + x_4)^2 - 2x_3 x_4 - x_1 x_2 x_3 x_4
$$

$$
= 1^2 - 2m + 1^2 - 2(1 + m) - m(1 + m) = -m^2 - 5m = -\left(m + \dfrac{5}{2}\right)^2 + \dfrac{25}{4} \le \dfrac{25}{4}.
$$

Vậy $\max Q = \dfrac{25}{4}$ khi $m = -\dfrac{5}{2}$ (thỏa mãn điều kiện $(*)$).

*Nhận xét:* Ghi nhận lời giải tốt của các bạn đến từ Bình Định, Hà Nội, Hà Tĩnh, Hưng Yên, Nghệ An, Phú Thọ, Quảng Bình, Sóc Trăng, Sơn La, Thanh Hóa, Thừa Thiên Huế, Vĩnh Long.

*Người phụ trách: Tạ Duy Phượng*

## Bài T8/550

**Đề bài.** Cho hình chóp tam giác $S.ABC$. $M$ là điểm bất kỳ trên mặt đáy $(ABC)$ và thuộc miền trong tam giác $ABC$. Qua $M$ kẻ các đường thẳng song song với các mặt $(SBC), (SCA), (SAB)$ theo thứ tự cắt $SA, SB, SC$ lần lượt tại $X, Y, Z$. Chứng minh rằng $V_{M.XYZ} \le \dfrac{2}{27} V_{S.ABC}$, trong đó ký hiệu $V_{M.XYZ}, V_{S.ABC}$ tương ứng là thể tích khối chóp $M.XYZ$ và $S.ABC$. Tìm vị trí của $M$ để đẳng thức xảy ra.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-06-2.svg' | relative_url }}" alt="Hình chóp S.ABC với điểm M thuộc miền trong tam giác ABC và các giao điểm X, Y, Z trong bài T8/550">
  <figcaption>Hình minh họa bài T8/550.</figcaption>
</figure>

Gọi $D, E, F$ thứ tự là giao điểm của các cặp đường thẳng $(AM, BC)$, $(BM, CA)$, $(CM, AB)$. Khi đó từ giả thiết bài toán có $MX \parallel SD$, $MY \parallel SE$, $MZ \parallel SF$. Đặt $x = \dfrac{MD}{AD},\; y = \dfrac{ME}{BE},\; z = \dfrac{MF}{CF}$. Sử dụng phương pháp diện tích trong tam giác $ABC$ dễ chứng minh được $x + y + z = 1$.

Ta có:

$$
\dfrac{V_{M.BCZY} }{V_{S.ABC} } = \dfrac{d(M, (SBC))}{d(A, (SBC))} \cdot \dfrac{S_{BCZY} }{S_{SBC} } = \dfrac{MD}{AD}\left(1 - \dfrac{S_{SYZ} }{S_{SBC} }\right) = \dfrac{MD}{AD}\left(1 - \dfrac{SY}{SB} \cdot \dfrac{SZ}{SC}\right) = \dfrac{MD}{AD}\left(1 - \dfrac{ME}{BE} \cdot \dfrac{MF}{CF}\right),
$$

suy ra $V_{M.BCZY} = x(1 - yz) V_{S.ABC}$.

Tương tự: $V_{M.ACZX} = y(1 - xz) V_{S.ABC}$ và $V_{M.ABYX} = z(1 - xy) V_{S.ABC}$.

Mặt khác:

$$
\dfrac{V_{S.XYZ} }{V_{S.ABC} } = \dfrac{SX}{SA} \cdot \dfrac{SY}{SB} \cdot \dfrac{SZ}{SC} = \dfrac{MD}{AD} \cdot \dfrac{ME}{BE} \cdot \dfrac{MF}{CF} = xyz \implies V_{S.XYZ} = xyz\, V_{S.ABC}.
$$

Từ đó:

$$
V_{M.XYZ} = V_{S.ABC} - V_{S.XYZ} - V_{M.BCZY} - V_{M.ACZX} - V_{M.ABYX}
$$

$$
= \big(1 - xyz - x(1 - yz) - y(1 - xz) - z(1 - xy)\big) V_{S.ABC} = (1 - x - y - z + 2xyz) V_{S.ABC} = 2xyz\, V_{S.ABC}
$$

$$
\le \dfrac{2}{27}(x + y + z)^3 V_{S.ABC} = \dfrac{2}{27} V_{S.ABC}.
$$

Đẳng thức xảy ra khi và chỉ khi $x = y = z = \dfrac{1}{3} \iff S_{BMC} = S_{CMA} = S_{AMB} = \dfrac{1}{3} S_{ABC}$, lúc đó $M$ là trọng tâm tam giác $ABC$.

*Nhận xét:* Từ lời giải bài T8/550 ta giải quyết được bài toán $(*)$: cho góc tam diện $S.xyz$ và điểm $M$ cố định nằm trong góc tam diện; mặt phẳng $(\alpha)$ thay đổi qua $M$ cắt $Sx, Sy, Sz$ tại $A, B, C$ thì $V_{S.ABC}$ nhỏ nhất khi $M$ là trọng tâm $\triangle ABC$. Ghi nhận lời giải đúng của ba bạn Trần Việt Anh (Hà Nội), Đinh Như Phát (Phú Yên), Nguyễn Tuấn Kiệt (Vĩnh Long).

*Người phụ trách: Hồ Quang Vinh*

## Bài T9/550

**Đề bài.** Có $9$ lô hàng dễ vỡ được đánh số lần lượt là $1, 2, \dots, 9$ cần phải đóng gói vào thùng chứa hàng hình vuông $3 \times 3$ gồm $9$ ô chứa. Một robot được lập trình lần lượt đóng gói từ lô hàng thứ nhất tới lô hàng thứ chín theo cách sau: mỗi lần đóng gói một lô hàng vào ô chứa, nó ưu tiên đóng gói mỗi lô hàng vào ô trống (tùy ý) không có cạnh chung với các ô chứa đã có hàng bên trong. Trong trường hợp không còn ô trống nào như vậy, nó mới đưa hàng vào một trong các ô trống tùy ý còn lại. Hỏi bằng cách đó có thể có bao nhiêu cách đóng gói lô hàng?

**Lời giải.** Ta đánh dấu $5$ ô vuông của bảng $3 \times 3$ (bốn ô góc và ô chính giữa) bằng chữ `x` như hình vẽ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-06-3.svg' | relative_url }}" alt="Bảng 3x3 đánh dấu 5 ô và hai khả năng xếp 3 lô hàng đầu tiên trong bài T9/550">
  <figcaption>Đánh dấu $5$ ô trên bảng $3 \times 3$ và hai khả năng ở Trường hợp 3.</figcaption>
</figure>

Ta xét ba trường hợp đối với ba lô hàng đầu tiên:

- **TH1:** *Ba lô hàng đầu tiên được đóng gói vào $3$ trong $5$ ô được đánh dấu.* Do $3$ ô bất kỳ được đánh dấu đều có chung cạnh với tất cả các ô không được đánh dấu nên năm lô hàng đầu tiên sẽ được đóng gói vào $5$ ô được đánh dấu ($5!$ cách). Sau đó bốn lô hàng còn lại được đóng vào $4$ ô không được đánh dấu ($4!$ cách). Số cách là $5! \cdot 4!$.
- **TH2:** *Ba lô hàng đầu tiên không được đóng gói vào ô nào trong $5$ ô được đánh dấu.* Do $3$ ô bất kỳ không được đánh dấu đều có chung cạnh với ít nhất một ô không được đánh dấu? (đúng hơn: với tất cả các ô được đánh dấu), nên bốn lô hàng đầu tiên sẽ được đóng gói vào cả $4$ ô không được đánh dấu ($4!$ cách), sau đó năm lô hàng còn lại được đóng vào $5$ ô được đánh dấu ($5!$ cách). Số cách là $4! \cdot 5!$.
- **TH3:** *Ba lô hàng đầu tiên được đặt vào cả những ô được đánh dấu và những ô không được đánh dấu.* Khi đó có hai khả năng đặt vào $3$ ô (chứa chữ `o` trên hình vẽ) và ảnh của chúng qua các phép quay góc $90^\circ, 180^\circ, 270^\circ$. Ở cả hai khả năng, mọi ô trống còn lại đều chung cạnh với ít nhất một ô đã đóng gói, nên ba lô hàng đầu có $3!$ cách xếp vào $3$ ô đó và sáu lô hàng còn lại có $6!$ cách xếp vào $6$ ô còn lại. Mỗi khả năng có $4$ hoán vị quay nên số cách trong trường hợp này là $2 \cdot 4 \cdot 3! \cdot 6!$.

Vậy tổng số cách đóng gói thỏa mãn là:

$$
5! \cdot 4! + 4! \cdot 5! + 8 \cdot 3! \cdot 6! = 40320.
$$

*Nhận xét:* Ghi nhận lời giải đúng của hai bạn Nguyễn Xuân Minh Đức (Hà Tĩnh) và Phạm Thị Mỹ Hạnh (Quảng Bình).

*Người phụ trách: Nguyễn Tiến Lâm*

## Bài T10/550

**Đề bài.** Cho dãy số $(u_n)$ xác định bởi

$$
\begin{cases} u_1 = 13 \\ u_{n+1} = u_n + 6(n + 1), \quad \forall n = 1, 2, \dots \end{cases}
$$

Chứng minh rằng không có số hạng nào của dãy số là lập phương của một số nguyên.

**Lời giải.** *(Dựa theo lời giải của bạn Phan Như Minh Châu, THPT chuyên Hà Tĩnh)*

Ta có $u_n = u_{n-1} + 6n,\; u_{n-1} = u_{n-2} + 6(n-1),\; \dots,\; u_2 = u_1 + 6 \cdot 2$. Cộng vế theo vế thu được:

$$
u_n = u_1 + 6 \cdot \dfrac{(n + 2)(n - 1)}{2} = 13 + 3(n^2 + n - 2) = 3n^2 + 3n + 7.
$$

*Nhận xét:* Với mọi số nguyên $a$, $a^3 \equiv 0 \text{ hoặc } \pm 1 \pmod 9$. Thật vậy: nếu $a \equiv 0 \pmod 3 \implies a^3 \equiv 0 \pmod 9$; nếu $a = 3k \pm 1 \implies a^3 = 27k^3 \pm 27k^2 + 9k \pm 1 \equiv \pm 1 \pmod 9$.

Mặt khác:
- Nếu $n \equiv 0 \pmod 3$ hoặc $n \equiv -1 \pmod 3$ thì $u_n = 3n(n + 1) + 7 \equiv 7 \pmod 9$.
- Nếu $n \equiv 1 \pmod 3$, đặt $n = 3k + 1$, thì $u_n = 3(3k + 1)(3k + 2) + 7 = 27k^2 + 27k + 13 \equiv 4 \pmod 9$.

Trong mọi trường hợp $u_n \not\equiv 0, \pm 1 \pmod 9$, nên không có số hạng nào của dãy là lập phương của một số nguyên.

*Nhận xét:* Ghi nhận lời giải tốt của các bạn đến từ Bình Định, Quảng Bình, Sóc Trăng, Phú Thọ, Thừa Thiên Huế.

*Người phụ trách: Đặng Hùng Thắng*

## Bài T11/550

**Đề bài.** Tìm các hàm $f: [0; 1] \to \mathbb{R}$ liên tục trên $[0; 1]$ và thỏa mãn $f(x) \ge 2x f(x^2)$ $(1)$.

**Lời giải.** *(Theo ý của đa số các bạn)*

Giả sử $f(x)$ thỏa mãn $(1)$. Từ $(1)$ ta có $f(0) \ge 0$ và $x f(x) \ge 2x^2 f(x^2)$ với mọi $x \in [0; 1]$, hay $g(x) \ge 2g(x^2)$, với $g(x) = x f(x)$ liên tục trên $[0; 1]$ và $g(1) \le 0$. Đổi biến suy ra:

$$
g(x) \le \dfrac{1}{2} g\left(x^{1/2}\right), \quad \forall x \in [0; 1] \quad (2).
$$

Bằng quy nạp từ $(2)$ ta có:

$$
g(x) \le \dfrac{1}{2} g\left(x^{1/2}\right) \le \dfrac{1}{2^2} g\left(x^{1/2^2}\right) \le \dots \le \dfrac{1}{2^n} g\left(x^{1/2^n}\right), \quad \forall n \in \mathbb{N}.
$$

Do $g(x)$ liên tục trên $[0; 1]$, chuyển qua giới hạn khi $n \to \infty$ (với $x \in (0; 1]$ thì $x^{1/2^n} \to 1$, còn $x = 0$ thì $g(0) = 0$) ta được $g(x) \le 0 \implies f(x) \le 0$ với mọi $x \in (0; 1]$, và do liên tục nên $f(x) \le 0,\; \forall x \in [0; 1]$ $(3)$.

- Xét $x \in \left[\dfrac{1}{2}; 1\right)$: ta có $2x \ge 1$ và $f(x^2) \le 0$ nên cần kiểm tra kỹ dấu: thực tế $f(x) \ge 2x f(x^2)$ kết hợp với $f(x^2) \le 0$? (Theo bản in tạp chí: $f(x) \ge 2x f(x^2) \ge f(x^2)$ nếu $f \ge 0$, còn với $f(x) \le 0$: nếu $x \in [1/2; 1)$ thì $2x \ge 1$ nên $2x f(x^2) \le f(x^2)$, do đó ta nên dùng $x \in (0; 1/2)$ trước hoặc lặp trực tiếp $f(x) \ge 2^n x^{2^n - 1} f(x^{2^n})$!)
  Theo bản in Tạp chí, lặp trực tiếp $(1)$ bằng quy nạp ta có với mọi $x \in [0; 1]$ và $n \in \mathbb{N}$:

$$
f(x) \ge 2x f(x^2) \ge 2x \cdot 2x^2 f(x^{2^2}) = 2^2 x^{2^2 - 1} f(x^{2^2}) \ge \dots \ge 2^n x^{2^n - 1} f(x^{2^n}).
$$

  - Với $x \in \left(0; \dfrac{1}{2}\right)$: $2^n x^{2^n - 1} = (2x)^n x^{2^n - n - 1} \to 0$ khi $n \to \infty$ và $f(x^{2^n}) \to f(0)$, suy ra $f(x) \ge 0$. Kết hợp với $(3)$ ta được $f(x) = 0,\; \forall x \in \left(0; \dfrac{1}{2}\right)$.
  - Với $x \in \left[\dfrac{1}{2}; 1\right)$: theo bản in tạp chí, $f(x) \ge \lim_{n \to \infty} f(x^{2^n}) = f(0) \ge 0$ (thực chất vì $x^{2^n} \to 0$, với $n$ đủ lớn $x^{2^n} \in (0; 1/2)$ nên $f(x^{2^n}) = 0$, kéo theo $f(x) \ge 2^n x^{2^n - 1} \cdot 0 = 0$), kết hợp với $(3)$ suy ra $f(x) = 0$ với mọi $x \in \left[\dfrac{1}{2}; 1\right)$.

Do $f(x)$ liên tục trên $[0; 1]$ nên $f(x) = 0$ với mọi $x \in [0; 1]$.

*Kết luận:* Bất phương trình hàm có nghiệm duy nhất $f(x) \equiv 0$.

*Nhận xét:* Ghi nhận lời giải đúng của các bạn Phan Trung Trực (Bình Định), Nguyễn Tuấn Kiệt (Vĩnh Long), Phạm Thị Mỹ Hạnh (Quảng Bình), Bạch Thái Sơn (Vĩnh Phúc).

*Người phụ trách: Nguyễn Văn Mậu*

## Bài T12/550

**Đề bài.** Cho tam giác nhọn $ABC$ không cân, nội tiếp đường tròn $(O)$, các tiếp tuyến với $(O)$ tại $B, C$ cắt nhau ở $X$, các đường cao $BE, CF$ của tam giác $ABC$ cắt nhau tại $H$, $EF$ cắt $XB, XC$ lần lượt tại $Z, Y$. Gọi $M$ là trung điểm của $BC$. Chứng minh $HM$ chia đôi cung $\widehat{YXZ}$.

**Lời giải.** *(Theo bạn Nguyễn Tấn Nguyên Chương, 10T1, THPT chuyên Lương Văn Chánh, Phú Yên)*

Ta sử dụng ba bổ đề quen thuộc:
- **Bổ đề 1.** Nếu $AD, BE, CF$ là các đường cao của tam giác $ABC$ thì trung điểm $M$ của $BC$ cũng là trung điểm của cung $\widehat{EDF}$ của đường tròn $(DEF)$.
- **Bổ đề 2.** Nếu các đường cao $AD, BE, CF$ của tam giác nhọn $ABC$ đồng quy tại $H$ thì $H$ là tâm đường tròn nội tiếp tam giác $DEF$.
- **Bổ đề 3.** Nếu hai tam giác $ABC$ và $A'B'C'$ có các cạnh tương ứng song song hoặc trùng nhau thì chúng là ảnh của nhau qua một phép vị tự hoặc một phép tịnh tiến.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-06-4.svg' | relative_url }}" alt="Hình vẽ bài T12/550 với phép vị tự biến tam giác DEF thành tam giác XYZ">
  <figcaption>Hình minh họa bài T12/550.</figcaption>
</figure>

*Trở lại bài toán:* Gọi $D$ là giao điểm của $BC$ và $AH$; $T$ là trung điểm cung $\widehat{YXZ}$ (của đường tròn $(XYZ)$); $S$ là giao điểm của $XD$ và $YZ$.

Theo Bổ đề 1, $M$ là trung điểm cung $\widehat{EDF}$ $(1)$. Theo Bổ đề 2, $H$ là tâm đường tròn nội tiếp tam giác $DEF$ $(2)$.

Dễ thấy $CY = EY,\; CM = EM,\; BZ = FZ,\; BM = FM$, do đó $M$ là tâm đường tròn nội tiếp tam giác $XYZ$ $(3)$.

Mặt khác $DE \parallel XY,\; DF \parallel XZ$ và $FE \equiv ZY$. Chú ý hai tam giác $DEF, XYZ$ không bằng nhau, theo Bổ đề 3 suy ra chúng là ảnh của nhau qua một phép vị tự và đương nhiên $S$ là tâm phép vị tự đó $(4)$.

Từ $(1)$ và $(4)$ suy ra $S, M, T$ thẳng hàng. Từ $(2), (3)$ và $(4)$ suy ra $S, H, M$ thẳng hàng. Vậy $H, M, T$ thẳng hàng (đpcm).

*Nhận xét:* Đường tròn $(O)$ chính là đường tròn Mixtilinear đối đỉnh $X$ của tam giác $XYZ$. Ghi nhận lời giải của các bạn đến từ Phú Thọ, Hà Nội, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Thừa Thiên Huế, Đà Nẵng.

*Người phụ trách: Nguyễn Minh Hà*

## Bài L1/550

**Đề bài.** Một con lắc lò xo đặt trên mặt bàn nằm ngang. Kéo quả cầu dọc theo trục lò xo đến vị trí $B$ rồi thả nhẹ cho con lắc dao động. Nếu không có ma sát thì tốc độ của quả cầu khi về tới vị trí $O$ (vị trí lò xo không biến dạng) là $2{,}5\text{ m/s}$. Trong thực tế, do có ma sát nên tốc độ của quả cầu khi về tới $O$ lần đầu tiên là $2{,}4\text{ m/s}$. Lấy $g = 10\text{ m/s}^2$; $BO = 10\text{ cm}$. Hệ số ma sát giữa quả cầu và mặt bàn là bao nhiêu?

**Lời giải.** Áp dụng định lý động năng cho chuyển động từ $B$ về $O$:
- Khi không có ma sát:

$$
\dfrac{1}{2} m v_0^2 - \dfrac{1}{2} m v_B^2 = A_{\text{đh} } = \dfrac{1}{2} k \cdot BO^2 \quad (1).
$$

- Khi có ma sát:

$$
\dfrac{1}{2} m v_0'^2 - \dfrac{1}{2} m v_B^2 = A_{\text{đh} } + A_{\text{ms} } = \dfrac{1}{2} k \cdot BO^2 - \mu mg \cdot BO \quad (2).
$$

Từ $(1)$ và $(2)$ suy ra $v_0^2 - v_0'^2 = 2\mu g \cdot BO$. Do đó:

$$
\mu = \dfrac{v_0^2 - v_0'^2}{2g \cdot BO} = \dfrac{2{,}5^2 - 2{,}4^2}{2 \cdot 10 \cdot 0{,}1} = 0{,}245.
$$

*Nhận xét:* Chúc mừng bạn Phạm Văn Anh (11 Lý, THPT chuyên Nguyễn Quang Diêu, Đồng Tháp) đã có lời giải đúng.

*Người phụ trách: Nguyễn Xuân Quang*

## Bài L2/550

**Đề bài.** Đoạn mạch điện $AB$ gồm hai đoạn mạch $AM$ và $MB$ nối tiếp nhau. Trên đoạn $AM$ chứa biến trở và cuộn cảm thuần, trên đoạn $MB$ chỉ chứa tụ điện. Đặt vào hai đầu $A, B$ một điện áp xoay chiều $u_{AB} = U\sqrt{2}\cos\left(100\pi t - \dfrac{\pi}{3}\right)$ (V) và điều chỉnh biến trở sao cho công suất tiêu thụ trên đoạn mạch $AB$ đạt cực đại $P_{\max} = 45\text{ W}$. Biết rằng khi đó điện áp trên đoạn mạch $AM$ có biểu thức $u_{AM} = 120\sqrt{2}\cos\left(100\pi t + \dfrac{\pi}{4}\right)$ (V). Điện dung của tụ có giá trị là bao nhiêu?

**Lời giải.** Sơ đồ mạch điện được mô tả ở hình (a) và giản đồ vectơ như hình (b).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/554/figures/fig-06-5.svg' | relative_url }}" alt="Sơ đồ mạch điện R-L-C và giản đồ vectơ điện áp trong bài L2/550">
  <figcaption>Sơ đồ mạch điện (a) và giản đồ vectơ (b) bài L2/550.</figcaption>
</figure>

Khi công suất tiêu thụ trên $AB$ đạt cực đại thì $R = |Z_L - Z_C|$ và $\widehat{NAB} = 45^\circ$.

Theo đề bài, độ lệch pha giữa $u_{AM}$ và $u_{AB}$ là $\widehat{MAB} = \dfrac{\pi}{4} - \left(-\dfrac{\pi}{3}\right) = 105^\circ$. Suy ra $\widehat{MAN} = 60^\circ$.

Do đó:

$$
U_R = U_{AM} \cos \widehat{MAN} = 120 \cos 60^\circ = 60\text{ V}, \qquad R = \dfrac{U_R^2}{P_{\max} } = \dfrac{60^2}{45} = 80\;\Omega,
$$

$$
U_L = U_{AM} \sin \widehat{MAN} = 120 \sin 60^\circ = 60\sqrt{3}\text{ V}, \qquad U_C = U_L + U_R = 60(\sqrt{3} + 1)\text{ V}.
$$

Từ $\dfrac{Z_C}{R} = \dfrac{U_C}{U_R} = \sqrt{3} + 1$, suy ra $Z_C = 80(\sqrt{3} + 1) \approx 218{,}6\;\Omega$ và $C = \dfrac{1}{\omega Z_C} \approx 15\;\mu\text{F}$.

*Nhận xét:* Chúc mừng bạn Phạm Văn Anh (Đồng Tháp) và Đỗ Văn Dương (Cần Thơ) đã có lời giải đúng.

*Người phụ trách: Đinh Thị Thái Quỳnh*
