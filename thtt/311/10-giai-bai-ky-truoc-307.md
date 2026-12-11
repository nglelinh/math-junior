---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 307)"
slug: "10-giai-bai-ky-truoc-307"
section: "Giải bài kì trước"
author: "Ban biên tập THTT"
issue: 311
month: "05"
year: 2003
magazine_pages: "14–21"
pages: "14–21"
lang: vi
permalink: /thtt/311/10-giai-bai-ky-truoc-307/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/311/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/307

*Tìm số đo các cạnh của tất cả các tam giác sao cho chúng đều là số nguyên dương mà số đo chu vi bằng số đo diện tích của cùng tam giác đó.*

**Lời giải.** Gọi số đo các cạnh của tam giác là $a, b, c$ và $2p = a + b + c$. Gọi $S$ là diện tích tam giác. Theo công thức Hê-rông $S^2 = p(p - a)(p - b)(p - c)$ và từ điều kiện của đề bài $S = 2p$ ta có:
$$4p^2 = p(p - a)(p - b)(p - c) \iff 4p = (p - a)(p - b)(p - c)$$
$$\iff 16(a + b + c) = (b + c - a)(c + a - b)(a + b - c). \qquad (1)$$
Đặt $b + c - a = x$, $c + a - b = y$, $a + b - c = z$ thì $x, y, z$ nguyên dương và $x + y = 2c$, $y + z = 2a$, $z + x = 2b$ $(2)$. Từ đó $x, y, z$ cùng tính chẵn lẻ, và do (1) thì $x, y, z$ đều là số chẵn: $x = 2u, y = 2v, z = 2t$ $(3)$. Thay vào (1) được:
$$4(u + v + t) = uvt. \qquad (4)$$
Giả sử $u \le v \le t$ thì $uvt = 4(u + v + t) \le 12t \implies u^2 \le uv \le 12 \implies u$ chỉ có thể nhận các giá trị $1, 2, 3$. Chú ý $u, v, t$ nguyên dương và $u \le v \le t$.

- Nếu $u = 1$, từ (4) có $vt = 4(v + t) + 4 \implies (v - 4)(t - 4) = 20$. Vì $20 = 1 \cdot 20 = 2 \cdot 10 = 4 \cdot 5$ thì $(u, v, t)$ nhận các giá trị $(1, 5, 24); (1, 6, 14); (1, 8, 9)$. Theo (2) và (3) thì $(a, b, c)$ nhận các giá trị $(29, 25, 6); (20, 15, 7); (17, 10, 9)$.
- Nếu $u = 2$, từ (4) có $vt = 2(v + t) + 2 \implies (v - 2)(t - 2) = 8$. Vì $8 = 1 \cdot 8 = 2 \cdot 4$ thì $(u, v, t)$ nhận các giá trị $(2, 3, 10); (2, 4, 6)$. Theo (2) và (3) thì $(a, b, c)$ nhận các giá trị $(13, 12, 5); (10, 8, 6)$.
- Nếu $u = 3$, từ (4) có $3vt = 4(v + t) + 12$ $(5)$. Vì $uv = 3v \le 12$ nên $v \le 4$. Thay $v = 3$ hoặc $v = 4$ vào (5) thì tìm được $t$ không nguyên.

Vậy tất cả có $5$ tam giác mà số đo 3 cạnh thỏa mãn đề bài xếp theo thứ tự $a \ge b \ge c$ là:
$$(29, 25, 6); \quad (20, 15, 7); \quad (17, 10, 9); \quad (13, 12, 5); \quad (10, 8, 6).$$

*Nhận xét (Việt Hải):* Đa số các bạn gửi bài giải đều tìm được $5$ nghiệm, nhưng một số bạn không chú ý lập luận để $u, v, t$ là số nguyên dương. Nhiều bạn ở Phú Thọ, Vĩnh Phúc, Hà Nội, Bắc Ninh, Hải Dương, Hải Phòng, Thanh Hóa, Quảng Trị, Quảng Ngãi, Phú Yên có lời giải tốt.

## Bài T2/307

*Tìm giá trị nhỏ nhất của biểu thức $(\sqrt{1 + a} + \sqrt{1 + b})(\sqrt{1 + c} + \sqrt{1 + d})$ trong đó $a, b, c, d$ là các số dương thỏa mãn điều kiện $abcd = 1$.*

**Lời giải.** *(Của đa số các bạn)*
Sử dụng bất đẳng thức Cô-si cho hai số dương, ta có $1 + a \ge 2\sqrt{a}$, $1 + b \ge 2\sqrt{b}$, với đẳng thức xảy ra chỉ khi $a = b = 1$, và do đó:
$$\sqrt{1 + a} + \sqrt{1 + b} \ge 2\sqrt[4]{(1 + a)(1 + b)} \ge 2\sqrt[4]{2\sqrt{a} \cdot 2\sqrt{b}} = 2\sqrt{2}\sqrt[8]{ab}. \qquad (1)$$
Đẳng thức chỉ xảy ra khi $a = b = 1$. Tương tự, ta có:
$$\sqrt{1 + c} + \sqrt{1 + d} \ge 2\sqrt{2}\sqrt[8]{cd}. \qquad (2)$$
Đẳng thức chỉ xảy ra khi $c = d = 1$. Nhân theo từng vế của (1) và (2) ta thu được:
$$(\sqrt{1 + a} + \sqrt{1 + b})(\sqrt{1 + c} + \sqrt{1 + d}) \ge 8\sqrt[8]{abcd} = 8,$$
với đẳng thức xảy ra chỉ khi $a = b = c = d = 1$. Vậy giá trị nhỏ nhất của biểu thức là $8$.

*Nhận xét (Vũ Đình Hòa):* Rất nhiều bạn giải đúng bài toán này, trong đó có nhiều bạn lớp 7, 8 nêu được biểu thức tổng quát cho nhiều số.

## Bài T3/307

*Giải hệ phương trình:*
$$\begin{cases}
\sqrt{x} + \sqrt{y} + \sqrt{z} = 3 \\
(1 + x)(1 + y)(1 + z) = \left(1 + \sqrt[3]{xyz}\right)^3.
\end{cases}$$

**Lời giải.** *(Của Thọ Thị Li Na, lớp 8/3, THPT An Phước, Ninh Phước, Ninh Thuận)*
Điều kiện: $x, y, z \ge 0$. Theo bất đẳng thức Cô-si, ta có:
$$\begin{aligned}
(1 + x)(1 + y)(1 + z) &= 1 + (x + y + z) + (xy + yz + zx) + xyz \\
&\ge 1 + 3\sqrt[3]{xyz} + 3\sqrt[3]{(xyz)^2} + \sqrt[3]{(xyz)^3} = \left(1 + \sqrt[3]{xyz}\right)^3.
\end{aligned}$$
Đẳng thức xảy ra khi và chỉ khi $x = y = z$, do đó hệ phương trình đã cho tương đương với:
$$\begin{cases} \sqrt{x} + \sqrt{y} + \sqrt{z} = 3 \\ x = y = z \end{cases} \iff x = y = z = 1.$$
Vậy hệ có một nghiệm duy nhất $(x; y; z) = (1; 1; 1)$.

*Nhận xét (Nguyễn Xuân Bình):* Một số bạn nêu bài toán tổng quát cho nhiều số; nhiều bạn ở Lạng Sơn, Thái Nguyên, Hòa Bình, Vĩnh Phúc, Hà Tây, Thanh Hóa, Nghệ An, Quảng Bình, Quảng Trị, Phú Yên, Đồng Nai, Bến Tre, Tây Ninh có lời giải gọn.

## Bài T4/307

*Cho hình bình hành $ABCD$. Lấy điểm $M$ trên cạnh $AB$ và điểm $N$ trên cạnh $CD$. Gọi $P$ là giao điểm của $AN$ và $DM$. Gọi $Q$ là giao điểm của $BN$ và $CM$. Chứng minh rằng $PQ$ luôn đi qua một điểm cố định khi $M$ và $N$ theo thứ tự di chuyển trên $AB$ và $CD$.*

**Lời giải.**
1) Nếu $PQ \parallel AB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/311/figures/giai-t4-307-1.svg' | relative_url }}" alt="Hình vẽ Bài T4/307 — Trường hợp PQ // AB">
</figure>

Ta có $\dfrac{MP}{PD} = \dfrac{MQ}{QC}$. Mà $\dfrac{MP}{PD} = \dfrac{AM}{DN}$ và $\dfrac{MQ}{QC} = \dfrac{MB}{NC}$. Từ đó:
$$\frac{MP}{PD} = \frac{MQ}{QC} = \frac{AM}{DN} = \frac{BM}{CN} = \frac{AM + BM}{DN + CN} = \frac{AB}{CD} = 1 = \frac{BO}{DO}$$
($O$ là trung điểm của $BD$). Như vậy $\dfrac{BO}{DO} = \dfrac{MP}{PD}$ nên $PO \parallel AB$. Mà $PQ \parallel AB$, do đó $P, O, Q$ thẳng hàng. Vậy $PQ$ đi qua điểm $O$ cố định.

2) Nếu $PQ$ cắt $AB$ ở $K$, cắt $CD$ ở $H$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/311/figures/giai-t4-307-2.svg' | relative_url }}" alt="Hình vẽ Bài T4/307 — Trường hợp PQ cắt AB và CD">
</figure>

Áp dụng định lí Mê-nê-la-uýt ta có:
$$\frac{DH}{HN} \times \frac{NP}{PA} \times \frac{AE}{ED} = 1; \qquad \frac{MP}{PD} \times \frac{DE}{EA} \times \frac{AK}{KM} = 1.$$
Nhân theo vế 2 đẳng thức trên và cùng với $\dfrac{NP}{PA} = \dfrac{DP}{PM}$ suy ra $DH \times AK = HN \times KM$. Mặt khác $BK \times CH = HN \times KM$.

Do đó $DH \times AK = BK \times CH$. Suy ra $\dfrac{DH}{CH} = \dfrac{BK}{AK}$. Từ đó $\dfrac{DH}{CH - DH} = \dfrac{BK}{AK - BK}$ hay $DH = BK$. Nên $\triangle EDH = \triangle FBK$, suy ra $DE = BF$.

Do đó $DEBF$ là hình bình hành, tức $EF$ đi qua trung điểm $DB$. Vậy $PQ$ đi qua 1 điểm cố định là $O$, trung điểm $DB$.

*Nhận xét (Vũ Kim Thủy):* Đa số các bạn quên xét trường hợp 1. Nhiều bạn ở Phú Thọ, Vĩnh Phúc, Hải Phòng, Hưng Yên, Hà Nội, Hà Nam, Nam Định, Nghệ An, Thừa Thiên – Huế, TP. HCM, Đồng Tháp giải tốt bài này.

## Bài T5/307

*Cho tứ giác lồi $ABCD$. Chứng minh rằng:*
$$\min\{AB, BC, CD, DA\} \le \frac{\sqrt{AC^2 + BD^2}}{2} \le \max\{AB, BC, CD, DA\}.$$

**Lời giải.** *(Của bạn Nguyễn Trung Kiên, 9H, THCS Lê Quý Đôn, Cầu Giấy, Hà Nội)*

1) Ta chứng minh $\dfrac{\sqrt{AC^2 + BD^2}}{2} \le \max\{AB, BC, CD, DA\}$ $(1)$.

Gọi $O$ là giao điểm của $AC$ và $BD$ (h. 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/311/figures/giai-t5-307-1.svg' | relative_url }}" alt="Hình 1 — Bài T5/307">
  <figcaption>Hình 1</figcaption>
</figure>

Không mất tính tổng quát giả sử $\widehat{AOB} = \widehat{COD} \ge 90^\circ$. Từ đó:
$$\begin{cases} AB^2 \ge OA^2 + OB^2 \\ CD^2 \ge OC^2 + OD^2 \end{cases} \implies AB^2 + CD^2 \ge OA^2 + OC^2 + OB^2 + OD^2$$
$$\implies AB^2 + CD^2 \ge \frac{(OA + OC)^2}{2} + \frac{(OB + OD)^2}{2} \implies 2\max\{AB^2, CD^2\} \ge AC^2 + BD^2$$
$$\implies \max\{AB^2, BC^2, CD^2, DA^2\} \ge \frac{AC^2 + BD^2}{4} \implies \max\{AB, BC, CD, DA\} \ge \frac{\sqrt{AC^2 + BD^2}}{2}.$$
Đẳng thức xảy ra ở (1) khi và chỉ khi $ABCD$ là hình thoi.

2) Ta chứng minh $\dfrac{\sqrt{AC^2 + BD^2}}{2} \ge \min\{AB, BC, CD, DA\}$ $(2)$.

- *Trường hợp 1:* $ABCD$ là hình bình hành (h. 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/311/figures/giai-t5-307-2.svg' | relative_url }}" alt="Hình 2 — Bài T5/307">
  <figcaption>Hình 2</figcaption>
</figure>

Từ đẳng thức quen biết $2(AB^2 + AD^2) = AC^2 + BD^2$ suy ra:
$$4\min\{AB^2, BC^2, CD^2, DA^2\} \le AC^2 + BD^2 \implies \min\{AB, BC, CD, DA\} \le \frac{\sqrt{AC^2 + BD^2}}{2}.$$

- *Trường hợp 2:* $ABCD$ không là hình bình hành. Ta chứng minh (2) trong trường hợp $ABCD$ không là hình thang (h. 3), còn chứng minh tương tự khi $ABCD$ là hình thang dành cho bạn đọc.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/311/figures/giai-t5-307-3.svg' | relative_url }}" alt="Hình 3 — Bài T5/307">
  <figcaption>Hình 3</figcaption>
</figure>

Không mất tổng quát, gọi $K$ và $L$ lần lượt là giao điểm của $AD$ và $BC$, $BA$ và $CD$, như ở hình 3. Dựng các hình bình hành $AEBD, CFBD$, suy ra $AEFC$ là hình bình hành. Gọi $O$ là giao điểm của $AF$ và $CE$.

Dễ thấy tia $BK$ nằm giữa hai tia $BA, BE$ và tia $CK$ nằm giữa hai tia $CA, CE$. Suy ra $B$ nằm trong góc $\widehat{ACE}$ $(3)$. Tương tự $B$ nằm trong góc $\widehat{CAF}$ $(4)$. Từ (3), (4) suy ra $B$ nằm trong tam giác $ACO$. Do đó:
$$BA + BC < OA + OC \implies 2\min\{BA, BC\} < \frac{AF + CE}{2}$$
$$\implies 2\min\{AB, BC, CD, DA\} < \frac{\sqrt{2(AF^2 + CE^2)}}{2} \quad (\text{theo BĐT Bu-nhi-a-côp-xki})$$
$$\implies 2\min\{AB, BC, CD, DA\} < \frac{\sqrt{4(AC^2 + AE^2)}}{2} \implies \min\{AB, BC, CD, DA\} < \frac{\sqrt{AC^2 + BD^2}}{2}$$
(vì $AE = BD$). Đẳng thức xảy ra ở (2) khi và chỉ khi $ABCD$ là hình thoi.

*Nhận xét (Nguyễn Minh Hà):* Cái khó của bài toán là ở BĐT (2); nhiều bạn chỉ chứng minh đúng trong một thế hình cụ thể. Bạn Nguyễn Mạnh Chiến (9A, THPT NK Trần Phú, Hải Phòng) đã chứng minh dựa vào định lí Sti-oa: $AB^2 \cdot CD + AC^2 \cdot DB = AD^2 \cdot BC + CD \cdot DB \cdot BC$.

## Bài T6/307

*Tìm tất cả các số tự nhiên $n \ge 3$ sao cho trong mặt phẳng tọa độ tồn tại đa giác đều mà $n$ đỉnh của nó đều có tọa độ nguyên.*

**Lời giải.** *(Của bạn Nguyễn Chí Hiệp, 12A1, PTCT, ĐHSP Hà Nội)*

- *Nhận xét 1.* Nếu một tam giác có ba đỉnh tọa độ nguyên thì diện tích của nó là một số hữu tỉ.
- *Nhận xét 2.* Với mỗi $n \in \mathbb{N}^*$ tồn tại đa thức $P_n(x)$ bậc $n$ có hệ số nguyên và hệ số cao nhất bằng $1$ sao cho $P_n(2\cos x) = 2\cos nx$ $(1)$. Thật vậy, xét $P_1(x) = x$, $P_2(x) = x^2 - 2$ và $P_{n+1}(x) = xP_n(x) - P_{n-1}(x)$ với $n \ge 2$. Bằng quy nạp dễ chứng minh (1).
- *Nhận xét 3.* Với $n \ge 3$ và $n \ne 4$ thì $\operatorname{tg}\dfrac{\pi}{n}$ là số vô tỉ. Thật vậy, giả sử $\operatorname{tg}\dfrac{\pi}{n} \in \mathbb{Q} \implies 2\cos\dfrac{2\pi}{n} = \dfrac{2\left(1 - \operatorname{tg}^2\frac{\pi}{n}\right)}{1 + \operatorname{tg}^2\frac{\pi}{n}} \in \mathbb{Q}$. Theo nhận xét 2:
$$P_n\left(2\cos\frac{2\pi}{n}\right) = 2\cos\left(n \cdot \frac{2\pi}{n}\right) = 2.$$
Vậy $2\cos\dfrac{2\pi}{n}$ là nghiệm hữu tỉ của đa thức monic hệ số nguyên $P_n(x) - 2 = 0$. Do đó $2\cos\dfrac{2\pi}{n} \in \mathbb{Z} \implies 2\cos\dfrac{2\pi}{n} \in \{0, \pm 1\} \implies n \in \{3, 4, 6\}$, mà $\operatorname{tg}\dfrac{\pi}{3} = \sqrt{3} \notin \mathbb{Q}$ và $\operatorname{tg}\dfrac{\pi}{6} = \dfrac{1}{\sqrt{3}} \notin \mathbb{Q}$ (mâu thuẫn).

Trở lại bài toán: Gọi $O$ là tâm của đa giác đều $A_1\dots A_n$ với các đỉnh có tọa độ nguyên. Khi đó theo nhận xét 1:
$$S_{A_1\dots A_n} = \frac{n}{4}A_1A_2^2\operatorname{cotg}\frac{\pi}{n} \in \mathbb{Q} \implies \operatorname{tg}\frac{\pi}{n} \in \mathbb{Q} \implies n = 4.$$
Với $n = 4$ ta dễ thấy tồn tại hình vuông có đỉnh tọa độ nguyên.

*Nhận xét (Đặng Hùng Thắng):* Bạn Vũ Hữu Phương (12T, Hòa Bình) và một số bạn khác dùng phép vị tự tâm $I$ tỉ số $k = 2\cos\dfrac{2\pi}{n} - 1$ (hoặc phương pháp lùi vô hạn trong THTT số 310).

## Bài T7/307

*Dãy số $(u_n)$ ($n = 1, 2, 3, \dots$) được xác định bởi $u_n = \displaystyle\sum_{k=1}^n \dfrac{(-1)^{k-1}}{k}$ với $n = 1, 2, 3, \dots$ Chứng minh rằng dãy số này có giới hạn và tìm giới hạn đó.*

**Lời giải.**

*Cách 1 (của Nguyễn Văn Việt, 11T, THPT Lê Quý Đôn, Quảng Trị và nhiều bạn khác).*
Ta viết:
$$u_{2m} = \sum_{k=1}^{2m} \frac{1}{k} - 2\sum_{k=1}^m \frac{1}{2k} = \sum_{k=1}^{2m} \frac{1}{k} - \sum_{k=1}^m \frac{1}{k} = \sum_{k=1}^m \frac{1}{m + k}.$$
Sử dụng phương pháp đạo hàm dễ chứng minh rằng $\ln(x + 1) < x < -\ln(1 - x)$ với $x \in (0, 1)$. Từ đó với $x = \dfrac{1}{m + k}$ ($k = 1, 2, \dots, m$) ta được:
$$\ln(2m + 1) - \ln(m + 1) < \sum_{k=1}^m \frac{1}{m + k} < \ln(2m) - \ln m \iff \ln\left(2 - \frac{1}{m + 1}\right) < u_{2m} < \ln 2.$$
Suy ra $\lim_{m \to \infty} u_{2m} = \ln 2$. Mặt khác $u_{2m+1} = u_{2m} + \dfrac{1}{2m + 1}$ nên $\lim_{m \to \infty} u_{2m+1} = \lim_{m \to \infty} u_{2m} = \ln 2$. Suy ra $\lim_{n \to \infty} u_n = \ln 2$.

*Cách 2.* Vì $f(x) = \dfrac{1}{x + 1} + \displaystyle\sum_{i=1}^n (-1)^i x^{i-1} = \dfrac{(-1)^n x^n}{1 + x}$ nên $f(x) > 0, \forall x > 0$ với $n$ chẵn. Do vậy nguyên hàm của nó là $F(x) = \ln(1 + x) + \displaystyle\sum_{i=1}^n \dfrac{(-1)^i x^i}{i}$ đồng biến trên $(0, +\infty)$ với $n$ chẵn và vì vậy $F(x) \ge F(0) = 0, \forall x \ge 0$. Tương tự, với $n$ lẻ thì $F(x) \le F(0) = 0, \forall x \ge 0$.

Với $x = 1$, ta được $F(1) = \ln 2 - u_n \ge 0$ với $n$ chẵn và $F(1) = \ln 2 - u_n \le 0$ với $n$ lẻ.

Mặt khác $u_{2k+2} = u_{2k} + \dfrac{1}{2k+1} - \dfrac{1}{2k+2} > u_{2k}$ nên dãy $\{u_{2k}\}$ tăng và bị chặn trên bởi $\ln 2$, do đó $\lim_{k\to\infty} u_{2k} = a \le \ln 2$. Tương tự $u_{2k+3} = u_{2k+1} - \dfrac{1}{2k+2} + \dfrac{1}{2k+3} < u_{2k+1}$ nên dãy $\{u_{2k+1}\}$ giảm và bị chặn dưới bởi $\ln 2$, do đó $\lim_{k\to\infty} u_{2k+1} = b \ge \ln 2$. Do $u_{2k+1} = u_{2k} + \dfrac{1}{2k+1}$ nên $a = b = \ln 2$, vậy $\lim_{n\to\infty} u_n = \ln 2$.

*Nhận xét (Nguyễn Văn Mậu):* Đây là bài toán giới hạn rất cơ bản của chương trình giải tích; nhiều bạn ở khắp các tỉnh thành có lời giải tốt.

## Bài T8/307

*Tìm giá trị lớn nhất của biểu thức $x_1^3 + x_2^3 + \dots + x_n^3 - x_1^4 - x_2^4 - \dots - x_n^4$, trong đó các số $x_i$ ($i = 1, 2, \dots, n$) thỏa mãn $0 \le x_i \le 1$ và $x_1 + x_2 + \dots + x_n = 1$.*

**Lời giải.** Với $n = 1$ giá trị của biểu thức bằng $0$. Xét với $n \ge 2$ ta có:
$$\begin{aligned}
x_1^3 + \dots + x_n^3 - x_1^4 - \dots - x_n^4
&= \sum_{i=1}^n x_i^3(1 - x_i) = \sum_{i \ne j} x_i^3 x_j = \sum_{i < j} x_i x_j(x_i^2 + x_j^2) \\
&\le \left(\sum_{i < j} x_i x_j\right)\left(x_1^2 + x_2^2 + \dots + x_n^2\right) \\
&\le \frac{1}{2}\left(\frac{2\sum_{i < j} x_i x_j + \sum_{i=1}^n x_i^2}{2}\right)^2 = \frac{1}{8}\left(\sum_{i=1}^n x_i\right)^4 = \frac{1}{8}.
\end{aligned}$$
Đẳng thức xảy ra khi và chỉ khi trong $x_1, x_2, \dots, x_n$ có nhiều nhất hai số dương và $2\sum_{i < j} x_i x_j = \sum_{i=1}^n x_i^2$, tức là $(n - 2)$ số bằng $0$ và hai số bằng $\dfrac{1}{2}$.

*Nhận xét (Nguyễn Minh Đức):* Đây là nội dung bài số 2 của Đề thi Toán quốc tế năm 1999. Tòa soạn nhận được lời giải của 60 bạn, đa số đều giải đúng.

## Bài T9/307

*Trong tam giác $ABC$ gọi $m_a, m_b, m_c$ theo thứ tự là độ dài trung tuyến xuất phát từ các đỉnh $A, B, C$ và $r_a, r_b, r_c$ theo thứ tự là bán kính đường tròn bàng tiếp ứng với các góc có đỉnh $A, B, C$. Chứng minh rằng:*
$$r_a^2 + r_b^2 + r_c^2 \ge m_a^2 + m_b^2 + m_c^2. \qquad (*)$$
*Đẳng thức xảy ra khi nào?*

**Lời giải.** *(Nguyễn Ngọc Tú, 10T, THPT Lam Sơn, Thanh Hóa; Nguyễn Đình Hiển, 11CT, THPT chuyên Lê Hồng Phong, TP. Hồ Chí Minh)*

Đặt $BC = a, CA = b, AB = c$; $2p = a + b + c$, $S$ là diện tích $\triangle ABC$. Ta có các hệ thức:
$$S = (p - a)r_a = (p - b)r_b = (p - c)r_c = \sqrt{p(p - a)(p - b)(p - c)}; \qquad m_a^2 + m_b^2 + m_c^2 = \frac{3}{4}(a^2 + b^2 + c^2).$$
Sử dụng các hệ thức này, BĐT $(*)$ cần chứng minh bây giờ có dạng:
$$p\left[\frac{(p - b)(p - c)}{p - a} + \frac{(p - c)(p - a)}{p - b} + \frac{(p - a)(p - b)}{p - c}\right] \ge \frac{3}{4}(a^2 + b^2 + c^2). \qquad (1)$$
Đặt $p - a = x, p - b = y, p - c = z$ ($x, y, z > 0$), thế thì $x + y + z = p$ và $a = y + z, b = z + x, c = x + y$. Khi đó (1) có dạng:
$$(x + y + z)\left(\frac{yz}{x} + \frac{zx}{y} + \frac{xy}{z}\right) \ge \frac{3}{4}\left[(y + z)^2 + (z + x)^2 + (x + y)^2\right]. \qquad (2)$$
Thật vậy, áp dụng BĐT Cô-si đối với ba số dương $x, y, z$ ta có:
$$x^2\left(\frac{y}{z} + \frac{z}{y}\right) + y^2\left(\frac{z}{x} + \frac{x}{z}\right) + z^2\left(\frac{x}{y} + \frac{y}{x}\right) \ge 2(x^2 + y^2 + z^2). \qquad (3)$$
Cộng vào hai vế của (3) tổng $yz + zx + xy$, ta được:
$$(x + y + z)\left(\frac{yz}{x} + \frac{zx}{y} + \frac{xy}{z}\right) \ge 2(x^2 + y^2 + z^2) + yz + zx + xy. \qquad (4)$$
Lại dùng BĐT Cô-si có $\dfrac{1}{2}(x^2 + y^2 + z^2) \ge \dfrac{1}{2}(yz + zx + xy)$ $(5)$, nên từ (4) và (5) ta được:
$$(x + y + z)\left(\frac{yz}{x} + \frac{zx}{y} + \frac{xy}{z}\right) \ge \frac{3}{2}(x^2 + y^2 + z^2 + yz + zx + xy) = \frac{3}{4}\left[(y + z)^2 + (z + x)^2 + (x + y)^2\right].$$
Đẳng thức ở $(*)$ xảy ra khi và chỉ khi $x = y = z \iff a = b = c$ hay $\triangle ABC$ đều.

*Nhận xét (Nguyễn Đăng Phất):* Nhiều bạn có cách giải hay và mở rộng mạnh hơn:
- Bạn Nguyễn Đăng Bình đưa $(*)$ về dạng $\sum\left(\operatorname{tg}\dfrac{A}{2} - \operatorname{tg}\dfrac{B}{2}\right)^2 \ge 0$.
- Bạn Vũ Hồng Nhật (Thái Bình) chứng minh $r_a^2 + r_b^2 + r_c^2 \ge m_a^2 + m_b^2 + m_c^2 + \dfrac{1}{4}\left[(a - b)^2 + (b - c)^2 + (c - a)^2\right]$.
- Bạn Nguyễn Đức Minh (Nghệ An) chứng minh $r_a^2 + r_b^2 + r_c^2 \ge m_a^2 + m_b^2 + m_c^2 + 2(R^2 - 4r^2)$.
- Bạn Bùi Hữu Đức (Vĩnh Phúc) chứng minh $r_a^2 + r_b^2 + r_c^2 + l_a^2 + l_b^2 + l_c^2 \ge 2(m_a^2 + m_b^2 + m_c^2)$.

## Bài T10/307

*Gọi $H$ và $O$ lần lượt là trực tâm và tâm đường tròn ngoại tiếp tam giác $ABC$ của tứ diện $SABC$ mà $SA, SB, SC$ vuông góc với nhau từng đôi một. Chứng minh rằng:*
$$\frac{OH^2}{SH^2} + 2 = \frac{1}{4\cos A \cdot \cos B \cdot \cos C}$$
*trong đó $\cos A, \cos B, \cos C$ là côsin các góc của $\triangle ABC$.*

**Lời giải.** *(Của bạn Hoàng Ngọc Minh, 12A1, THPT chuyên Hùng Vương, Phú Thọ)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/311/figures/giai-t10-307.svg' | relative_url }}" alt="Hình vẽ Bài T10/307 — Tứ diện vuông SABC">
</figure>

Gọi $R$ là bán kính đường tròn ngoại tiếp tam giác $ABC$; $D, E$ lần lượt là giao điểm của $AH$ với $BC$ và với đường tròn $(O)$. Chú ý rằng $\triangle ABC$ là tam giác nhọn suy ra $H$ nằm trong $\triangle ABC$ và do đó $H$ nằm trong đường tròn $(O)$. Vì $\triangle SAD$ vuông tại $S$ và $HD = DE$ (các bạn tự chứng minh) nên:
$$\mathscr{P}_{H/(O)} = R^2 - OH^2 = AH \cdot HE = 2AH \cdot HD = 2SH^2.$$
Từ đó suy ra:
$$\frac{OH^2}{SH^2} + 2 = \frac{R^2}{SH^2}. \qquad (1)$$
Mặt khác gọi $F$ là giao điểm của $CH$ với $AB$ thì có:
$$\begin{aligned}
SH^2 = AH \cdot HD &= \left(\frac{AF}{\sin B}\right)\left(\frac{BD}{\operatorname{tg} C}\right) = \left(\frac{AC \cdot \cos A}{\sin B}\right)\left(\frac{AB \cdot \cos B \cdot \cos C}{\sin C}\right) \\
&= 2R\cos A \cdot 2R\cos B \cdot \cos C = 4R^2 \cdot \cos A \cdot \cos B \cdot \cos C. \qquad (2)
\end{aligned}$$
Từ (1) và (2) suy ra:
$$\frac{OH^2}{SH^2} + 2 = \frac{1}{4\cos A \cdot \cos B \cdot \cos C} \quad (\text{đpcm}).$$

*Nhận xét (Hồ Quang Vinh):* Hầu hết các bạn dùng đường thẳng Ơ-le và công thức Lép-nit (hoặc vectơ). Bạn Khổng Minh Thảo (11T, THPT Nguyễn Trãi, Hải Dương) áp dụng định lí "Con nhím" (THTT số 170, 6/1989) suy ra $\dfrac{\overrightarrow{HA}}{a^2} + \dfrac{\overrightarrow{HB}}{b^2} + \dfrac{\overrightarrow{HC}}{c^2} = \vec{0}$, từ đó cho lời giải rất đẹp.

## Bài L1/307

*Một con lắc lò xo nằm ngang có khối lượng không đáng kể và độ cứng $k = 100\text{ N/m}$, chiều dài tự nhiên $l_0 = 80\text{ cm}$, quả nặng $Q$ có khối lượng $m = 400\text{ g}$. Bỏ qua mọi ma sát, $\pi^2 = 10$. Chọn trục $Ox$ cùng chiều với trục lò xo, quả nặng ở vị trí cân bằng $O$ như hình vẽ. Kéo $Q$ lệch khỏi vị trí cân bằng theo chiều dương của trục một đoạn $4\text{ cm}$ rồi thả nhẹ, $Q$ chuyển động ngược chiều dương của trục $2\text{ cm}$ thì người ta giữ chặt điểm $G_1$ của lò xo với $GG_1 = 61{,}5\text{ cm}$. Viết phương trình dao động của $Q$ sau khi giữ chặt điểm $G_1$?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/311/figures/giai-l1-307.svg' | relative_url }}" alt="Hình vẽ Bài L1/307 — Con lắc lò xo nằm ngang">
</figure>

**Lời giải.** Tại thời điểm bắt đầu giữ chặt $G_1$ với $GG_1 = 61{,}5\text{ cm}$ thì lò xo có chiều dài $l = l_0 + x = 82\text{ cm}$, do đó chiều dài của đoạn lò xo từ $G_1$ đến vật là $l' = 82 - 61{,}5 = 20{,}5\text{ cm}$. Ta thấy $\dfrac{l'}{l} = \dfrac{1}{4}$ suy ra đoạn lò xo từ $G_1$ đến vật có chiều dài tự nhiên bằng $l'_0 = \dfrac{l_0}{4} = 20\text{ cm}$ và có độ cứng $k'$ thỏa mãn $\dfrac{k'}{k} = \dfrac{l_0}{l'_0} \implies k' = 4k = 400\text{ N/m}$. Như vậy sau khi giữ chặt $G_1$ ta có con lắc lò xo mới $(k', m)$, vị trí cân bằng mới $O'$ của quả nặng có tọa độ $x_{O'} = \overline{OO'} = G_1O' - G_1O = 1{,}5\text{ cm}$.

Nếu chọn $O'$ làm gốc tọa độ thì phương trình dao động của $Q$ có dạng $x = A\sin(\omega t + \varphi)$, với $\omega = \sqrt{\dfrac{k'}{m}} = 10\pi\text{ rad/s}$. Tại thời điểm $t = 0$:
$$x_0 = 2 - 1{,}5 = 0{,}5\text{ cm} = A\sin\varphi; \qquad v_0 = \omega A\cos\varphi = -\sqrt{\frac{k}{m}}\sqrt{4^2 - 2^2} = -5\pi \cdot 2\sqrt{3}\text{ cm/s}.$$
Từ đó tìm được $A \approx 1{,}80\text{ cm}$; $\varphi \approx 2{,}86\text{ rad}$, suy ra $x \approx 1{,}80\sin(10\pi t + 2{,}86)\text{ (cm)}$.

Trở lại gốc tọa độ $O$, phương trình dao động của $Q$ là:
$$X = 1{,}80\sin(10\pi t + 2{,}86) + 1{,}5 \text{ (cm)}.$$

*Nhận xét (Mai Anh):* Các bạn ở Yên Bái, Hải Phòng, Bình Định, Phú Thọ, Bạc Liêu, Nam Định, Hải Dương, Hà Tây, Vĩnh Phúc có lời giải và đáp số đúng.

## Bài L2/307

*Có hai bình 1 và 2 chứa $6$ lít và $2$ lít nước tương ứng ở nhiệt độ lần lượt là $80^\circ\text{C}$ và $20^\circ\text{C}$. Ban đầu người ta đổ một số lít nước ở bình 1 sang bình 2. Sau khi đã có cân bằng nhiệt ở bình 2, người ta lại đổ nước từ bình 2 sang bình 1 sao cho thể tích nước ở hai bình bằng nhau, thì thấy nhiệt độ bình 1 còn lại là $70^\circ\text{C}$. Hỏi ban đầu đã đổ bao nhiêu lít nước từ bình 1 sang bình 2? Tính nhiệt độ của nước bình 2 sau khi đã đổ nước từ bình 2 sang bình 1. Bỏ qua sự mất nhiệt với môi trường ngoài và bình đựng chất lỏng.*

**Lời giải.** Thể tích nước ở mỗi bình sau lần trao đổi nhiệt cuối cùng là $(6 + 2) : 2 = 4\text{ lít}$. Kí hiệu $V$ (lít) là thể tích lượng nước đổ lúc đầu từ bình 1 sang bình 2 và $t^\circ\text{C}$ là nhiệt độ của nước ở bình 2 sau khi đã có cân bằng nhiệt. Phương trình cân bằng nhiệt là:
$$DV(80 - t) = D \cdot 2(t - 20) \implies V(80 - t) = 2(t - 20) \qquad (1)$$
($D$ là khối lượng riêng của nước). Khi đó thể tích nước ở bình 2 và bình 1 tương ứng là $(V + 2)$ và $(6 - V)$. Do đó thể tích nước sau đó đã đổ từ bình 2 sang bình 1 là $(V + 2 - 4) = (V - 2)$. Phương trình cân bằng nhiệt lúc này là:
$$D(V - 2)(70 - t) = D(6 - V)(80 - 70) \implies (V - 2)(70 - t) = 10(6 - V). \qquad (2)$$
Từ (1) và (2) tìm được $t = 60^\circ\text{C}$ và $V = 4\text{ lít}$.

*Nhận xét (Mai Anh):* Phần lớn các bạn gửi đến đều có đáp số đúng, trong đó có rất nhiều bạn học sinh lớp 8, lớp 9 ở Đồng Nai, Hải Phòng, Thanh Hóa, Vĩnh Phúc, Hà Tĩnh, Hà Tây, Nghệ An.
