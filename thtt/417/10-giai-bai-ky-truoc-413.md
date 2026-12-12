---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 413)"
slug: "10-giai-bai-ky-truoc-413"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 417
month: "03"
year: 2012
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/417/10-giai-bai-ky-truoc-413/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/417/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

## Bài T1/413

*Trên các mảnh bìa ta viết tất cả các số có năm chữ số từ $11111$ đến $99999$ sau đó xáo trộn các mảnh bìa rồi đặt chúng thành một dãy để được một số. Chứng minh rằng số mới được tạo thành không thể là lũy thừa của $2$.*

**Lời giải.** Gọi số được tạo thành là $A$, ta sẽ chứng minh rằng $A$ chia hết cho $m = 11111$. Thật vậy, có tất cả $99999 - 11111 + 1 = 88889$ số có năm chữ số từ $11111$ đến $99999$. Tách số $A$ thành tổng các số hạng mà mỗi số hạng có dạng $\overline{abcde} \cdot 10^{5n}$ với $n = 0, 1, 2, \dots, 88888$. Đặt $\overline{abcde} = s$ thì mỗi số hạng có dạng $s \cdot 10^{5n} = s \cdot (11111 \cdot 9 + 1)^n = s(m \cdot 9 + 1)^n$.

Ta thấy tích hai số $(m \cdot k + 1)(m \cdot h + 1) = m(mkh + k + h) + 1 = m \cdot t + 1$ (với $k, h, t = mkh + k + h$ là các số nguyên) lại có dạng $m \cdot t + 1$. Từ đó

$$s \cdot 10^{5n} = s(m \cdot 9 + 1)^n = s(m \cdot v + 1) = m \cdot v \cdot s + s,$$

tức là số $s \cdot 10^{5n}$ và số $s$ khi chia cho $m = 11111$ thì có cùng số dư. Như vậy số $A$ khi chia cho $m = 11111$ có cùng số dư với số $B$ là tổng của $88889$ các số từ $11111$ đến $99999$.

Ta xét

$$\begin{aligned} B &= 11111 + 11112 + \dots + 99998 + 99999 \\ B &= 99999 + 99998 + \dots + 11112 + 11111 \end{aligned}$$

thì $2B = (11111 + 99999) \cdot 88889 = 11111 \cdot 888890$, suy ra số $B$ chia hết cho $11111$, do đó số $A$ cũng chia hết cho $11111$. Vì lũy thừa của $2$ không có ước số lẻ nên $A$ không thể là lũy thừa của $2$. $\blacksquare$

**Nhận xét.** Một số bạn chỉ ra rằng số $A$ chia hết cho $3$, điều này không đúng. Số dư của $A$ khi chia cho $3$ bằng số dư của tổng các chữ số của $A$ khi chia cho $3$ và cũng bằng số dư của $B$ khi chia cho $3$. Tổng của ba số nguyên liên tiếp chia hết cho $3$ nên tổng của $88887 = 3 \cdot 29629$ số nguyên liên tiếp từ $11113$ đến $99999$ chia hết cho $3$, số $11111$ chia cho $3$ dư $2$, do đó số $B$ chia cho $3$ dư $2$, suy ra số $A$ chia cho $3$ dư $2$.
*Việt Hải*

---

## Bài T2/413

*Tìm tất cả các bộ ba số nguyên tố $a, b, c$ đôi một khác nhau thỏa mãn điều kiện*

$$20abc < 30(ab + bc + ca) < 21abc \quad (1)$$

**Lời giải** *(Theo đa số các bạn).* Ta có

$$(1) \Leftrightarrow \frac{2}{3} < \frac{1}{a} + \frac{1}{b} + \frac{1}{c} < \frac{7}{10} \quad (2)$$

Vì vai trò của $a, b, c$ như nhau nên ta có thể giả sử $a > b > c > 1$. Khi đó $\dfrac{1}{a} < \dfrac{1}{b} < \dfrac{1}{c}$.

Từ $(2)$ ta có $\dfrac{2}{3} < \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} < \dfrac{3}{c} \Rightarrow 2c < 9$ suy ra $c \in \{2; 3\}$.

- **Với $c = 2$**, thay vào $(2)$ ta được

$$\frac{2}{3} < \frac{1}{a} + \frac{1}{b} + \frac{1}{2} < \frac{7}{10} \Leftrightarrow \frac{1}{6} < \frac{1}{a} + \frac{1}{b} < \frac{1}{5} \quad (3)$$

Từ $(3)$ ta có $\dfrac{1}{6} < \dfrac{1}{a} + \dfrac{1}{b} < \dfrac{2}{b}$ và $\dfrac{1}{b} < \dfrac{1}{5} \Rightarrow 5 < b < 12 \Rightarrow b \in \{7; 11\}$.
  - Với $b = 7$, từ $(3)$ ta có $\dfrac{1}{6} < \dfrac{1}{a} + \dfrac{1}{7} < \dfrac{1}{5} \Leftrightarrow \dfrac{1}{42} < \dfrac{1}{a} < \dfrac{2}{35} \Leftrightarrow 17\dfrac{1}{2} < a < 42 \Rightarrow a \in \{19; 23; 29; 31; 37; 41\}$.
  - Với $b = 11$, từ $(3)$ ta có $\dfrac{1}{6} < \dfrac{1}{a} + \dfrac{1}{11} < \dfrac{1}{5} \Rightarrow \dfrac{5}{66} < \dfrac{1}{a} < \dfrac{6}{55} \Rightarrow 9\dfrac{1}{6} < a < 13\dfrac{1}{5} \Rightarrow a = 13$ (do $a > b$).

- **Với $c = 3$**, thay vào $(2)$ ta có

$$\frac{2}{3} < \frac{1}{a} + \frac{1}{b} + \frac{1}{3} < \frac{7}{10} \Leftrightarrow \frac{1}{3} < \frac{1}{a} + \frac{1}{b} < \frac{11}{30} \quad (4)$$

Từ $(4)$ ta có $\dfrac{1}{3} < \dfrac{1}{a} + \dfrac{1}{b} < \dfrac{2}{b} \Rightarrow b < 6 \Rightarrow b = 5$ (do $b > c$).
Thay $b = 5$ vào $(4)$ ta có $\dfrac{1}{3} < \dfrac{1}{a} + \dfrac{1}{5} < \dfrac{11}{30} \Rightarrow \dfrac{2}{15} < \dfrac{1}{a} < \dfrac{1}{6} \Leftrightarrow 6 < a < 7\dfrac{1}{2} \Rightarrow a = 7$.

Như vậy, ta tìm được $8$ bộ ba số nguyên tố $(a; b; c)$ là $(19; 7; 2)$, $(23; 7; 2)$, $(29; 7; 2)$, $(31; 7; 2)$, $(37; 7; 2)$, $(41; 7; 2)$, $(13; 11; 2)$, $(7; 5; 3)$. Dễ thấy các bộ số này đều thỏa mãn $(2)$. Vậy các bộ số $(a; b; c)$ cần tìm là $8$ bộ số trên cùng các hoán vị của nó (tổng số có $48$ bộ). $\blacksquare$

*(Nhận xét: Có nhiều bạn ở Vĩnh Phúc, Thanh Hóa, Hà Tĩnh, Quảng Ngãi, Đồng Tháp gửi lời giải tốt — Trần Hữu Nam.)*

---

## Bài T3/413

*Cho tam giác $ABC$. Trên đường trung tuyến $AD$ lấy điểm $O$ sao cho $\dfrac{AO}{AD} = k$ ($0 < k < 1$). Các tia $BO, CO$ cắt các cạnh $AC, AB$ lần lượt tại $E, F$. Xác định $k$ để $S_{AEOF} = \dfrac{1}{15}S_{ABC}$.*

**Lời giải.** Qua $A$ kẻ đường thẳng song song với $BC$, cắt các tia $BO, CO$ lần lượt tại $K, H$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/417/figures/t3-413.svg' | relative_url }}" alt="Hình vẽ giải Bài T3/413">
</figure>

Từ giả thiết $\dfrac{AO}{AD} = k$ suy ra $\dfrac{AO}{OD} = \dfrac{k}{1 - k}$. Theo định lí Thales ta có

$$\frac{AH}{DC} = \frac{AO}{OD} = \frac{k}{1 - k} \Rightarrow \frac{AH}{BC} = \frac{k}{2(1 - k)},$$

mà $\dfrac{AF}{FB} = \dfrac{AH}{BC}$ (do $AH \parallel BC$), suy ra

$$\frac{AF}{FB} = \frac{k}{2(1 - k)} \Rightarrow \frac{AF}{AB} = \frac{k}{2 - k} \Rightarrow \frac{S_{AOF}}{S_{ABD}} = \frac{AF}{AB} \cdot \frac{AO}{AD} = \frac{k^2}{2 - k} \quad (1)$$

Tương tự, ta có

$$\frac{S_{AOE}}{S_{ADC}} = \frac{k^2}{2 - k} \quad (2)$$

Mặt khác do $DB = DC$ nên $S_{ABD} = S_{ADC} = \dfrac{1}{2}S_{ABC}$ $(3)$. Từ $(1), (2)$ và $(3)$ suy ra

$$\frac{S_{AEOF}}{S_{ABC}} = \frac{k^2}{2 - k} = \frac{1}{15} \Leftrightarrow 15k^2 + k - 2 = 0 \Leftrightarrow k = \frac{1}{3}; \; k = -\frac{2}{5} \; (\text{loại}).$$

Vậy $k = \dfrac{1}{3}$ là giá trị cần tìm. $\blacksquare$

**Nhận xét.** Đây là bài toán sử dụng kiến thức về định lí Thales và tính chất của dãy tỉ số bằng nhau. Ngoài cách giải nêu trên, một số bạn kẻ qua $D$ đường thẳng song song với $BE$ hoặc $CF$, cũng đi đến kết quả tương tự. *(Nhiều bạn trên toàn quốc có lời giải tốt — Nguyễn Xuân Bình.)*

---

## Bài T4/413

*Giải phương trình*

$$\sqrt{x^2 + x + 19} + \sqrt{7x^2 + 22x + 28} + \sqrt{13x^2 + 43x + 37} = 3\sqrt{3}(x + 3).$$

**Lời giải.** Nhận thấy $\sqrt{a^2} = |a| \ge a$, đẳng thức xảy ra khi $a \ge 0$. Ta có:

$$\sqrt{x^2 + x + 19} = \sqrt{\left(x + \frac{1}{2}\right)^2 + \frac{75}{4}} \ge \sqrt{\frac{75}{4}} = \frac{5\sqrt{3}}{2};$$

$$\sqrt{7x^2 + 22x + 28} = \sqrt{(2x + 1)^2 + 3(x + 3)^2} \ge \sqrt{3(x + 3)^2} \ge \sqrt{3}(x + 3);$$

$$\sqrt{13x^2 + 43x + 37} = \sqrt{\left(x + \frac{1}{2}\right)^2 + 3\left(2x + \frac{7}{2}\right)^2} \ge \sqrt{3\left(2x + \frac{7}{2}\right)^2} \ge \sqrt{3}\left(2x + \frac{7}{2}\right).$$

Gọi vế trái của phương trình là $A$ thì

$$A \ge \frac{5\sqrt{3}}{2} + \sqrt{3}(x + 3) + \sqrt{3}\left(2x + \frac{7}{2}\right) = \sqrt{3}\left(\frac{5}{2} + 3 + \frac{7}{2} + 3x\right) = 3\sqrt{3}(x + 3).$$

Do đó $A = 3\sqrt{3}(x + 3)$ khi và chỉ khi các BĐT trên đều trở thành đẳng thức, tức là

$$\begin{cases} x + \dfrac{1}{2} = 0 \\[4pt] 2x + 1 = 0 \\ x + 3 \ge 0 \\[4pt] 2x + \dfrac{7}{2} \ge 0 \end{cases} \Leftrightarrow x = -\frac{1}{2}.$$

Vậy phương trình đã cho có nghiệm duy nhất $x = -\dfrac{1}{2}$. $\blacksquare$

*(Nhận xét: Các bài giải gửi đến tòa soạn đều sử dụng phương pháp bất đẳng thức tương tự như trên — Phạm Thị Bạch Ngọc.)*

---

## Bài T5/413

*Cho tam giác $ABC$ vuông tại $A$. $D$ là một điểm nằm trong tam giác đó sao cho $CD = CA$; $M$ là một điểm trên cạnh $AB$ sao cho $\widehat{BDM} = \dfrac{1}{2}\widehat{ACD}$; $N$ là giao điểm của $MD$ và đường cao $AH$ của tam giác $ABC$. Chứng minh rằng $DM = DN$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/417/figures/t5-413.svg' | relative_url }}" alt="Hình vẽ giải Bài T5/413">
</figure>

Vẽ đường tròn $(C; CA)$ cắt đường thẳng $BD$ tại $E$ ($E \neq D$), khi đó $BA$ là tiếp tuyến của đường tròn. Ta có $BD \cdot BE = BA^2$ (do $\triangle BDA \backsim \triangle BAE$), $BH \cdot BC = BA^2$ (hệ thức lượng trong tam giác vuông $ABC$), suy ra

$$BH \cdot BC = BD \cdot BE \Rightarrow \frac{BD}{BH} = \frac{BC}{BE} \Rightarrow \triangle BDH \backsim \triangle BCE \text{ (c.g.c)}$$

$$\Rightarrow \widehat{BHD} = \widehat{BEC} \text{ và tứ giác } DHCE \text{ nội tiếp}$$

$$\Rightarrow \widehat{BHD} = \widehat{BEC} = \widehat{CDE} = \widehat{CHE} \Rightarrow \widehat{AHD} = \widehat{AHE}.$$

Mà $AH \perp BC$ nên $HA, HB$ tương ứng là phân giác trong và phân giác ngoài của góc $\widehat{DHE}$. Do đó, nếu $I$ là giao điểm của $AH$ và $BE$ thì

$$\frac{ID}{IE} = \frac{HD}{HE} = \frac{BD}{BE} \quad (*)$$

Theo giả thiết, ta có $\widehat{MDB} = \dfrac{1}{2}\widehat{ACD} = \widehat{AEB}$ nên $MN \parallel AE$. Do đó $\dfrac{MD}{AE} = \dfrac{BD}{BE}$, $\dfrac{DN}{AE} = \dfrac{DI}{IE}$. Kết hợp với $(*)$ ta có $\dfrac{MD}{AE} = \dfrac{DN}{AE} \Rightarrow DM = DN$. $\blacksquare$

**Nhận xét.** Đây là một bài toán khó và có rất ít bạn tham gia giải. Một số bạn đưa ra cách giải khác không cần kẻ đường phụ qua 3 bước chứng minh các cặp tam giác đồng dạng $\triangle BMD \backsim \triangle BDA$ (g.g), $\triangle CHD \backsim \triangle CDB$ (c.g.c), $\triangle AND \backsim \triangle ADH$ (g.g). Tuy nhiên lời giải trên với điểm phụ $E$ là sự kết nối rất đẹp giữa giả thiết và kết luận. *(Phan Thị Minh Nguyệt)*

---

## Bài T6/413

*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. $F$ là một điểm bất kì thuộc cung $\overset{\frown}{AB}$ (không chứa $C$) ($F$ khác $A$ và $B$). $M$ là điểm chính giữa của cung $\overset{\frown}{BC}$ (không chứa $A$); $N$ là điểm chính giữa của cung $\overset{\frown}{AC}$ (không chứa $B$). Đường thẳng qua $C$ song song với $MN$ cắt lại đường tròn $(O)$ tại $P$. Gọi $I, I_1, I_2$ lần lượt là tâm đường tròn nội tiếp các tam giác $ABC, FAC, FBC$. $PI$ cắt lại đường tròn $(O)$ tại $G$. Chứng minh rằng bốn điểm $I_1, F, G, I_2$ cùng nằm trên một đường tròn.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/417/figures/t6-413.svg' | relative_url }}" alt="Hình vẽ giải Bài T6/413">
</figure>

Nhận xét rằng $I_1 \in NF$; $I_2 \in FM$. Ta có

$$\widehat{MI_2 B} = \widehat{I_2 FB} + \widehat{I_2 BF} = \frac{1}{2}\widehat{CAB} + \frac{1}{2}\widehat{FBC} \quad (1)$$

Mặt khác

$$\widehat{MBI_2} = \widehat{MBC} + \widehat{CBI_2} = \frac{1}{2}\widehat{CAB} + \frac{1}{2}\widehat{FBC} \quad (2)$$

Từ $(1)$ và $(2)$ suy ra $\widehat{MI_2 B} = \widehat{MBI_2}$ hay tam giác $MBI_2$ cân tại $M$. Tóm lại ta có

$$MB = MC = MI = MI_2 \quad (3)$$

Tương tự có

$$NA = NC = NI = NI_1 \quad (4)$$

Từ giả thiết suy ra tứ giác $CPNM$ là hình thang cân nên $PM = NC = NI$; $NP = MC = MI$. Từ đó tứ giác $NPMI$ là hình bình hành, suy ra

$$S_{MPG} = S_{NPG} \Leftrightarrow \frac{1}{2}MP \cdot MG \cdot \sin\widehat{PMG} = \frac{1}{2}NP \cdot NG \cdot \sin\widehat{PNG} \Rightarrow MP \cdot MG = NP \cdot NG \quad (5)$$

Mặt khác $NP = MI_2$; $MP = NI_1$ nên từ $(5)$ ta có $\dfrac{MG}{MI_2} = \dfrac{NG}{NI_1}$. Kết hợp với $\widehat{I_1 NG} = \widehat{I_2 MG}$ (cùng chắn $\overset{\frown}{FG}$) suy ra $\triangle NI_1 G \backsim \triangle MI_2 G$. Do đó $\widehat{NGI_1} = \widehat{MGI_2} \Rightarrow \widehat{NGM} = \widehat{I_1 G I_2}$. Lại vì $\widehat{NGM} = \widehat{I_1 F I_2}$ suy ra $\widehat{I_1 G I_2} = \widehat{I_1 F I_2}$, hay bốn điểm $F, I_1, I_2, G$ cùng nằm trên một đường tròn (đpcm). $\blacksquare$

**Nhận xét.** Một số bạn cho lời giải bài T6/413 bằng cách xét phép nghịch đảo cực $C$ với phương tích $k > 0$ bất kì. *(Hồ Quang Vinh)*

---

## Bài T7/413

*Giải phương trình*

$$(2\sin x - 3)(4\sin^2 x - 6\sin x + 3) = 1 + 3\sqrt[3]{6\sin x - 4}.$$

**Lời giải.** Biến đổi phương trình, ta được

$$8(\sin^3 x - 3\sin^2 x + 3\sin x - 1) = 2 + 3\sqrt[3]{6\sin x - 4} \Leftrightarrow (2\sin x - 2)^3 = 2 + 3\sqrt[3]{6\sin x - 4} \quad (1)$$

Đặt $u = 2\sin x - 2$; $v = \sqrt[3]{6\sin x - 4}$, suy ra $\sin x = \dfrac{u + 2}{2} = \dfrac{v^3 + 4}{6}$. Kết hợp với $(1)$, ta được hệ phương trình

$$\begin{cases} u^3 = 3v + 2 & (2) \\ v^3 = 3u + 2 & (3) \end{cases}$$

Trừ theo vế của $(2)$ cho $(3)$, thu được

$$u^3 - v^3 = 3(v - u) \Leftrightarrow (u - v)(u^2 + uv + v^2 + 3) = 0 \quad (4)$$

Ta có $u^2 + uv + v^2 + 3 = \left(u + \dfrac{v}{2}\right)^2 + \dfrac{3v^2}{4} + 3 > 0$. Do đó $(4) \Leftrightarrow u = v$. Thay vào PT $(2)$, ta được

$$u^3 - 3u - 2 = 0 \Leftrightarrow (u + 1)^2(u - 2) = 0 \Leftrightarrow \left[\begin{aligned} u &= -1 \\ u &= 2. \end{aligned}\right.$$

- Với $u = -1$ thì $2\sin x - 2 = -1 \Leftrightarrow \sin x = \dfrac{1}{2} \Leftrightarrow x = \dfrac{\pi}{6} + 2k\pi$ hoặc $x = \dfrac{5\pi}{6} + 2k\pi$ ($k \in \mathbb{Z}$).
- Với $u = 2$ thì $2\sin x - 2 = 2 \Leftrightarrow \sin x = 2$ (loại).

Vậy phương trình có nghiệm là $x = \dfrac{\pi}{6} + 2k\pi$ hoặc $x = \dfrac{5\pi}{6} + 2k\pi$ ($k \in \mathbb{Z}$). $\blacksquare$

**Nhận xét.** Ngoài ra có thể giải bài toán bằng cách khác: biến đổi phương trình thành

$$(2\sin x - 2)^3 + 3(2\sin x - 2) = (6\sin x - 4) + 3\sqrt[3]{6\sin x - 4} \quad (5)$$

nhận thấy hàm số $f(t) = t^3 + 3t$ luôn đồng biến (vì $f'(t) = 3t^2 + 3 > 0$) nên từ $(5)$ suy ra $f(2\sin x - 2) = f(\sqrt[3]{6\sin x - 4}) \Leftrightarrow 2\sin x - 2 = \sqrt[3]{6\sin x - 4}$. *(Nguyễn Anh Dũng)*

---

## Bài T8/413

*Xét bốn số thực $x, y, z, t$ thuộc đoạn $\left[\dfrac{1}{2}; \dfrac{2}{3}\right]$. Tìm giá trị nhỏ nhất và giá trị lớn nhất của biểu thức*

$$P = 9\left(\frac{x + z}{x + t}\right)^2 + 16\left(\frac{z + t}{x + y}\right)^2.$$

**Lời giải.** Sử dụng BĐT Cauchy ta có

$$P \ge \frac{24(x + z)(z + t)}{(x + t)(x + y)} \ge \frac{24\left(x + \dfrac{1}{2}\right)\left(\dfrac{1}{2} + t\right)}{(x + t)\left(\dfrac{2}{3} + \dfrac{2}{3}\right)} = \frac{18\left(x + \dfrac{1}{2}\right)\left(t + \dfrac{1}{2}\right)}{x + t}.$$

Lại có $\dfrac{t + \dfrac{1}{2}}{x + t} = 1 - \dfrac{x - \dfrac{1}{2}}{x + t} \ge 1 - \dfrac{x - \dfrac{1}{2}}{x + \dfrac{1}{2}} = \dfrac{1}{x + \dfrac{1}{2}}$. Suy ra $P \ge 18$. Vậy $\min P = 18$, đạt được khi $x = y = \dfrac{2}{3}$, $z = t = \dfrac{1}{2}$.

Mặt khác, ta có

$$\frac{x + z}{x + t} \le \frac{x + \dfrac{2}{3}}{x + t} = 1 + \frac{\dfrac{2}{3} - t}{x + t} \le 1 + \frac{\dfrac{2}{3} - t}{\dfrac{1}{2} + t} = \frac{7}{3(2t + 1)}, \qquad \frac{z + t}{x + y} \le \frac{\dfrac{2}{3} + t}{\dfrac{1}{2} + \dfrac{1}{2}} = \frac{3t + 2}{3}.$$

Do đó $P \le \dfrac{49}{(2t + 1)^2} + \dfrac{16}{9}(3t + 2)^2 = f(t)$. Ta có

$$f'(t) = -\frac{196}{(2t + 1)^3} + \frac{32}{3}(3t + 2) = \frac{32(3t + 2)(2t + 1)^3 - 588}{(2t + 1)^3} > 0, \quad \forall t \in \left[\frac{1}{2}; \frac{2}{3}\right].$$

Vậy $f(t)$ là hàm số đồng biến trên $\left[\dfrac{1}{2}; \dfrac{2}{3}\right]$. Suy ra $P \le f\left(\dfrac{2}{3}\right) = \dfrac{337}{9}$.

Vậy $\max P = \dfrac{337}{9}$, đạt được khi và chỉ khi $x = y = \dfrac{1}{2}$; $z = t = \dfrac{2}{3}$. $\blacksquare$

*(Nhận xét: Có rất ít bạn tham gia giải bài toán trên và chỉ có 4 bạn cho lời giải đúng — Nguyễn Thanh Hồng.)*

---

## Bài T9/413

*Chứng minh rằng với mỗi số nguyên tố cho trước $p$ thì tồn tại những số tự nhiên $x, y, z, t$ thỏa mãn $x^2 + y^2 + z^2 - tp = 0$ và $0 < t < p$.*

**Lời giải** *(Theo bạn Trần Chí Công, 12A1 Toán, THPT chuyên ĐH Vinh, Nghệ An).*
- Với $p = 2$ ta chọn $x = 0, y = z = t = 1$.
- Với $p > 2$. Xét tập $A = \{x^2\}$ với $x \in \left\{0, 1, 2, \dots, \dfrac{p - 1}{2}\right\}$ và tập $B = \{-y^2 - 1\}$ với $y \in \left\{0, 1, 2, \dots, \dfrac{p - 1}{2}\right\}$.

Nhận xét: Nếu $i, j \in \left\{0, 1, 2, \dots, \dfrac{p - 1}{2}\right\}$ và $i^2 \equiv j^2 \pmod p$ thì $i = j$. Thật vậy $i^2 - j^2 = (i - j)(i + j) \;\vdots\; p$. Vì $0 \le |i - j| \le i + j \le p - 1 < p$ nên ta phải có $i = j$.

Từ nhận xét trên suy ra các phần tử của $A$ là phân biệt ($\bmod p$). Các phần tử của $B$ là phân biệt ($\bmod p$). Mà $|A| + |B| = p + 1 > p$ nên tồn tại $x_0 \in \left\{0, 1, 2, \dots, \dfrac{p - 1}{2}\right\}$ và $y_0 \in \left\{0, 1, 2, \dots, \dfrac{p - 1}{2}\right\}$ sao cho $x_0^2 \equiv -y_0^2 - 1 \pmod p \Leftrightarrow x_0^2 + y_0^2 + 1 = tp$ với $t \in \mathbb{N}^*$.

Ta có

$$0 < t = \frac{x_0^2 + y_0^2 + 1}{p} \le \frac{2\left(\dfrac{p - 1}{2}\right)^2 + 1}{p} = \frac{p^2 - 2p + 3}{2p} < p \quad (\text{vì } (p + 3)(p - 1) > 0).$$

Vậy ta lấy $x = x_0, y = y_0, z = 1$. $\blacksquare$

*(Đặng Hùng Thắng)*

---

## Bài T10/413

*Xét dãy số $(u_n)$ được cho bởi $u_1 = a$; $u_{n+1} = \dfrac{(\sqrt{2} + 1)u_n - 1}{\sqrt{2} + 1 + u_n}$ ($n \ge 1$).*
a) *Tìm điều kiện của $a$ để mọi số hạng của dãy số đều xác định.*
b) *Tìm $a$ để $u_{2011} = 2011$.*

**Lời giải.** Đặt $x = \cot\dfrac{\pi}{8}$. Chú ý $1 = \cot\dfrac{\pi}{4} = \dfrac{x^2 - 1}{2x} \Rightarrow x = \sqrt{2} + 1$ (vì $x > 0$). Giả sử $a = \cot\alpha$, $0 < \alpha < \pi$. Khi đó

$$u_2 = \frac{\cot\dfrac{\pi}{8} \cdot \cot\alpha - 1}{\cot\dfrac{\pi}{8} + \cot\alpha} = \cot\left(\alpha + \frac{\pi}{8}\right).$$

Tương tự, chứng minh bằng quy nạp ta có $u_n = \cot\left(\alpha + \dfrac{(n - 1)\pi}{8}\right)$ ($n \in \mathbb{N}^*$). Do đó dãy số $(u_n)_{n=1}^\infty$ tuần hoàn với chu kì $T = 8$.

a) Từ nhận xét trên ta suy ra mọi số hạng của dãy số $(u_n)_{n=1}^\infty$ đều xác định khi và chỉ khi

$$\alpha + \frac{m\pi}{8} \neq k\pi \; (k \in \mathbb{Z}), \; \forall m = 1, 2, 3, 4, 5, 6, 7 \Leftrightarrow \cot\alpha \neq \cot\frac{l\pi}{8}, \; \forall l = 1, 2, 3, 4, 5, 6, 7$$

$$\Leftrightarrow a \notin \left\{\pm(\sqrt{2} + 1), \pm(\sqrt{2} - 1), \pm 1, 0\right\}.$$

b) Ta có $u_{2011} = u_3 = \cot\left(\alpha + \dfrac{\pi}{4}\right) = \dfrac{\cot\alpha \cdot \cot\dfrac{\pi}{4} - 1}{\cot\alpha + \cot\dfrac{\pi}{4}} = \dfrac{a - 1}{a + 1}$. Do đó

$$u_{2011} = 2011 \Leftrightarrow \frac{a - 1}{a + 1} = 2011 \Leftrightarrow a = -\frac{2012}{2010} = -\frac{1006}{1005}. \quad \blacksquare$$

*(Nguyễn Minh Đức)*

---

## Bài T11/413

*Tìm tất cả các hàm số $f: \mathbb{N}^* \to \mathbb{N}^*$ thỏa mãn điều kiện*

$$\frac{f(x + y) + f(x)}{2x + f(y)} = \frac{2y + f(x)}{f(x + y) + f(y)}, \quad \forall x, y \in \mathbb{N}^* \quad (1)$$

**Lời giải** *(Theo đa số các bạn).*
- Từ $(1)$ cho $x = n, y = n$, ta được $f(2n) = 2n$ với mọi $n \in \mathbb{N}^*$. Vậy $f(x) = x$ với mọi $x$ chẵn.
- Xét các cặp số lẻ $x, y$ tùy ý. Khi đó $x + y$ là số chẵn nên $f(x + y) = x + y$. Từ $(1)$ suy ra

$$\frac{x + y + f(x)}{2x + f(y)} = \frac{2y + f(x)}{x + y + f(y)} \Leftrightarrow (x - y)^2 + (y - x)f(x) + (x - y)f(y) = 0$$

$$\Leftrightarrow (x - y)(x - y - f(x) + f(y)) = 0 \Rightarrow f(x) - x = f(y) - y$$

với mọi $x, y$ lẻ; $x \neq y$, hay $f(x) = x + c$, với mọi $x$ lẻ, $c \in \mathbb{Z}$ là hằng số $(2)$.
- Xét các cặp số $x$ chẵn, $y$ lẻ tùy ý. Khi đó $x + y$ là số lẻ nên $f(x + y) = x + y + c$; $f(x) = x$; $f(y) = y + c$. Từ $(1)$ suy ra

$$\frac{(x + y + c) + x}{2x + (y + c)} = \frac{2y + x}{(x + y + c) + (y + c)},$$

nên $c = 0$. Vậy $(2)$ cho ta $f(x) = x$ với mọi $x$ lẻ. Do đó $f(x) = x$ với mọi $x \in \mathbb{N}^*$.

Thử lại, ta thấy hàm số này thỏa mãn điều kiện bài toán.

**Kết luận.** Hàm số cần tìm là $f(x) = x$, $\forall x \in \mathbb{N}^*$. $\blacksquare$

*(Nguyễn Văn Mậu)*

---

## Bài T12/413

*Cho tam giác $ABC$, $\widehat{BAC} \neq 90^\circ$. $D$ là điểm cố định trên cạnh $BC$. $P$ là điểm nằm trong tam giác $ABC$. Gọi $B_1, C_1$ lần lượt là hình chiếu của $P$ lên $AC, AB$. $DB_1$ cắt $AB$ tại $C_2$, $DC_1$ cắt $AC$ tại $B_2$. $Q$ là giao điểm khác $A$ của các đường tròn ngoại tiếp tam giác $AB_1 C_1$ và $AB_2 C_2$. Chứng minh rằng đường thẳng $PQ$ luôn đi qua một điểm cố định khi $P$ di chuyển.*

**Lời giải.** Trước hết, xin giới thiệu không chứng minh ba bổ đề quen thuộc:
- **Bổ đề 1.** Cho hai đường tròn $(O_1), (O_2)$ cắt nhau tại $A, B$. Đường thẳng $m$ qua $B$ và theo thứ tự cắt $(O_1), (O_2)$ tại $M_1, M_2$ (khác $B$). Đường thẳng $n$ qua $B$ và theo thứ tự cắt $(O_1), (O_2)$ tại $N_1, N_2$ (khác $B$). Khi đó các tam giác $AM_1 M_2, AN_1 N_2$ đồng dạng cùng hướng.
- **Bổ đề 2.** Cho hai tam giác $ABC, A'B'C'$ và các điểm $M, M'$ theo thứ tự thuộc các đường thẳng $BC, B'C'$ sao cho $\dfrac{\overline{MB}}{\overline{MC}} = \dfrac{\overline{M'B'}}{\overline{M'C'}}$. Khi đó các tam giác $ABC, A'B'C'$ đồng dạng cùng hướng (ngược hướng) khi và chỉ khi các tam giác $ABM, A'B'M'$ đồng dạng cùng hướng (ngược hướng).
- **Bổ đề 3.** Các tam giác $OAB, OA'B'$ đồng dạng cùng hướng khi và chỉ khi các tam giác $OAA', OBB'$ đồng dạng cùng hướng.

Trở lại giải bài toán T12. Trên $AB, AC$ theo thứ tự lấy các điểm $F, E$ sao cho tứ giác $AFDE$ là hình bình hành. Gọi $H$ là trực tâm của tam giác $DEF$ (hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/417/figures/t12-413.svg' | relative_url }}" alt="Hình vẽ giải Bài T12/413">
</figure>

Vì $B_1, C_1$ theo thứ tự là hình chiếu của $P$ trên $AC, AB$ nên đường tròn ngoại tiếp tam giác $AB_1 C_1$ chính là đường tròn đường kính $AP$. Do $Q \in (AB_1 C_1)$ nên

$$\widehat{APQ} = 90^\circ \quad (1)$$

*(Chính xác là $\widehat{AQP} = 90^\circ$ vì $AP$ là đường kính.)*

Theo Bổ đề 1, các tam giác $QB_1 B_2, QC_1 C_2$ đồng dạng cùng hướng $(2)$. Vì $ED \parallel AC_1$ và $FD \parallel AB_2$ nên theo định lí Thales,

$$\frac{\overline{EB_2}}{\overline{EA}} = \frac{\overline{DB_2}}{\overline{DC_1}} = \frac{\overline{FA}}{\overline{FC_1}} \Rightarrow \overline{EB_2} \cdot \overline{FC_1} = \overline{EA} \cdot \overline{FA}.$$

Tương tự $\overline{EB_1} \cdot \overline{FC_2} = \overline{EA} \cdot \overline{FA} \Rightarrow \overline{EB_2} \cdot \overline{FC_1} = \overline{EB_1} \cdot \overline{FC_2}$. Do đó

$$\frac{\overline{EB_1}}{\overline{EB_2}} = \frac{\overline{FC_1}}{\overline{FC_2}} \quad (3)$$

Từ $(2)$ và $(3)$ (theo Bổ đề 2) suy ra các tam giác $QB_1 E, QC_1 F$ đồng dạng cùng hướng. Từ đó, theo Bổ đề 3, các tam giác $QEF, QB_1 C_1$ đồng dạng cùng hướng. Vì $A, Q, B_1, C_1$ cùng thuộc một đường tròn và $AE, AF$ theo thứ tự vuông góc với $HE, HF$ nên

$$(QE, QF) \equiv (QB_1, QC_1) \equiv (AB_1, AC_1) \equiv (AE, AF) \equiv (HE, HF) \pmod{180^\circ}.$$

Do đó năm điểm $Q, E, F, A, H$ cùng thuộc một đường tròn. Từ $EA \parallel FD$ và $H$ là trực tâm của tam giác $DEF$ có

$$(QA, QH) \equiv (EA, EH) \equiv (FD, EH) \equiv 90^\circ \pmod{180^\circ}.$$

Nói cách khác $\widehat{AQH} = 90^\circ$ $(4)$. Từ $(1)$ và $(4)$ suy ra $P, Q, H$ thẳng hàng. Điều đó có nghĩa là đường thẳng $PQ$ luôn đi qua điểm $H$ cố định. $\blacksquare$

**Nhận xét.**
1) Để có một lời giải hoàn chỉnh cho bài toán này cần phải có những hiểu biết cơ bản về khái niệm hướng (xem các Bổ đề 1, 2, 3).
2) Không cần các giả thiết "$D$ thuộc $BC$" và "$P$ nằm trong tam giác $ABC$", đường thẳng $PQ$ vẫn đi qua $H$.
3) Có thể chứng minh đẳng thức $\dfrac{\overline{EB_1}}{\overline{EB_2}} = \dfrac{\overline{FC_1}}{\overline{FC_2}}$ bằng khái niệm tỉ số kép: $\dfrac{\overline{EB_1}}{\overline{EB_2}} = (B_1 B_2 E) = D(B_1 B_2 EF) = D(C_2 C_1 EF) = D(C_1 C_2 FE) = (C_1 C_2 F) = \dfrac{\overline{FC_1}}{\overline{FC_2}}$. *(Nguyễn Minh Hà)*

---

## Bài L1/413

*Có hai người ban đầu đứng ở các vị trí $A$ và $B$ trên hai con đường thẳng song song $Ax$ và $By$, cách nhau đoạn $AB = L = 540\text{ m}$; $AB$ vuông góc với $Ax$ và $By$, giữa $Ax$ và $By$ là một cánh đồng. Người thứ nhất chuyển động trên đường từ $A$ tới $D$ với vận tốc $v_1 = 4\text{ m/s}$. Người thứ hai khởi hành từ $B$ cùng lúc với người thứ nhất và muốn chuyển động đến gặp người thứ nhất theo đường $BMD$ (hình vẽ). Vận tốc chuyển động của người thứ hai trên đường $BM$ là $v'_2 = 13\text{ m/s}$ và trên cánh đồng $MD$ là $v_2 = 5\text{ m/s}$. Tìm khoảng thời gian ngắn nhất từ lúc khởi hành tới lúc hai người gặp nhau và tính các khoảng cách $BM, AD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/417/figures/l1-413.svg' | relative_url }}" alt="Hình vẽ giải Bài L1/413">
</figure>

**Lời giải.** Gọi $t$ là thời gian từ lúc hai người khởi hành đến khi gặp nhau (tại điểm $D$), $t_1$ là thời gian để người thứ hai đi hết đoạn $BM$, ta có

$$\begin{aligned} BM &= v'_2 t_1 = 13t_1 & (1) \\ MD &= v_2(t - t_1) = 5(t - t_1) & (2) \\ AD &= v_1 t = 4t & (3) \end{aligned}$$

Từ hình vẽ ta có $AD = BM + \sqrt{MD^2 - L^2}$ $(4)$. Thay các biểu thức $(1), (2)$ và $(3)$ vào $(4)$ ta được

$$4t = 13t_1 + \sqrt{25(t - t_1)^2 - 540^2}.$$

Suy ra $t = \sqrt{25t_1^2 + 32400} - 3t_1$ $(5)$.

Đạo hàm bậc nhất biểu thức trên theo $t_1$ rồi cho bằng $0$ ta tìm được $t_1 = 27\text{ (s)}$. Khi ấy $t = t_{\min} = 144\text{ (s)}$. Từ đó ta tính được $BM = 351\text{ (m)}$; $AD = 576\text{ (m)}$. $\blacksquare$

*(Nguyễn Xuân Quang)*

---

## Bài L2/413

*Cho mạch điện như hình vẽ, $u_{AB} = 120\sqrt{2}\sin 100\pi t\text{ (V)}$. Cuộn dây thuần cảm có hệ số tự cảm $L$. Điện trở ampe kế không đáng kể. Điện trở $R$ có thể thay đổi được.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/417/figures/l2-413.svg' | relative_url }}" alt="Hình vẽ giải Bài L2/413">
</figure>

1) *Khi $R = 60\,\Omega$, cho khóa $K$ chuyển từ vị trí $1$ sang vị trí $2$ thì số chỉ ampe kế không thay đổi, nhưng hai dòng điện lệch pha nhau $\dfrac{\pi}{2}$.*
   a) *Xác định hệ số tự cảm $L$ và điện dung $C$.*
   b) *Cho điện dung $C$ tăng lên $\sqrt{3}$ lần. Khi khóa $K$ để ở $1$ hay ở $2$ thì hai dòng điện lệch pha bao nhiêu? Viết biểu thức của hai dòng điện đó.*
2) *Để khóa $K$ ở vị trí $2$, cho tần số dòng điện tăng lên hai lần nhưng giữ nguyên giá trị hiệu dụng của $U_{AB} = 120\text{ V}$, sau đó thay đổi $R$ để công suất tiêu thụ trong mạch đạt cực đại. Xác định giá trị điện trở và công suất cực đại lúc đó.*

**Lời giải.**

1) a) Ta có $\tan\varphi_1 \cdot \tan\varphi_2 = -1$;

$$\frac{-Z_C}{R} \cdot \frac{Z_L}{R} = -1; \quad Z_C \cdot Z_L = R^2 = 3600 \quad (1)$$

Do $I_1 = I_2$ nên $Z_1 = Z_2 \Rightarrow Z_1^2 = Z_2^2 \Rightarrow R^2 + Z_C^2 = R^2 + Z_L^2 \Rightarrow Z_L = Z_C$ $(2)$.

Từ $(1)$ và $(2)$ ta có

$$Z_L = Z_C = 60\,(\Omega) \Rightarrow L = \frac{0{,}6}{\pi}\text{ (H)}; \quad C = \frac{10^{-3}}{6\pi}\text{ (F)}.$$

b) Khi $C$ tăng $\sqrt{3}$ lần thì $Z_C$ giảm $\sqrt{3}$ lần: $Z_C = \dfrac{60}{\sqrt{3}} = 20\sqrt{3}\,(\Omega)$, $\tan\varphi_1 = -\dfrac{Z_C}{R} = -\dfrac{1}{\sqrt{3}} \Rightarrow \varphi_1 = -\dfrac{\pi}{6}$.

Khi khóa $K$ ở $1$ thì $Z_1 = \dfrac{R}{\cos\varphi_1} = \dfrac{60}{\frac{\sqrt{3}}{2}} = 40\sqrt{3}\,(\Omega)$, $I_{01} = \dfrac{120\sqrt{2}}{40\sqrt{3}} = \sqrt{6}\text{ (A)}$. Suy ra

$$i_1 = \sqrt{6}\sin\left(100\pi t + \frac{\pi}{6}\right)\text{ (A)}.$$

Khi khóa $K$ ở $2$ thì $\tan\varphi_2 = \dfrac{Z_L}{R} = 1 \Rightarrow \varphi_2 = \dfrac{\pi}{4}$, $Z_2 = \dfrac{R}{\cos\frac{\pi}{4}} = 60\sqrt{2}\,(\Omega)$, $I_{02} = \dfrac{120\sqrt{2}}{60\sqrt{2}} = 2\text{ (A)} \Rightarrow i_2 = 2\sin\left(100\pi t - \dfrac{\pi}{4}\right)\text{ (A)}$.

Hiệu số pha giữa $i_1$ và $i_2$ là $\dfrac{\pi}{6} - \left(-\dfrac{\pi}{4}\right) = \dfrac{5\pi}{12}$.

2) Khi tần số dòng điện tăng lên hai lần thì $Z'_L = 2Z_L = 2 \cdot 60 = 120\,(\Omega)$. Công suất tiêu thụ

$$\mathcal{P} = \frac{R U_{AB}^2}{R^2 + Z_L^{\prime 2}} = \frac{U_{AB}^2}{R + \dfrac{Z_L^{\prime 2}}{R}}.$$

Để $\mathcal{P}$ cực đại thì $R + \dfrac{Z_L^{\prime 2}}{R}$ phải cực tiểu. Sử dụng bất đẳng thức Cauchy ta có $R + \dfrac{Z_L^{\prime 2}}{R} \ge 2Z'_L$. Dấu bằng xảy ra khi $R = Z'_L = 120\,(\Omega)$. Khi đó $\mathcal{P}_{\max} = \dfrac{U_{AB}^2}{R + \dfrac{Z_L^{\prime 2}}{R}} = 60\text{ (W)}$. $\blacksquare$

*(Nguyễn Văn Thuận)*
