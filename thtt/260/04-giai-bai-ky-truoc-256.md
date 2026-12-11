---
layout: thtt_article
title: "Giải bài kì trước (Các bài T1/256 – T10/256 và L1/256 – L2/256)"
slug: "04-giai-bai-ky-truoc-256"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 260
month: "02"
year: 1999
magazine_pages: "4–11"
pages: "4–11"
lang: vi
permalink: /thtt/260/04-giai-bai-ky-truoc-256/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/260/photos/banner-giai-bai-ki-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Các lớp THCS

### Bài T1/256
Tìm số có $6$ chữ số $\overline{abcdeg}$ sao cho
$$\overline{abcdeg} = (\overline{abc} + \overline{deg})^2.$$

**Lời giải** *(của Ngô Xuân Bách, 9A, PT Nguyễn Trãi, TP. Hải Dương, Hải Dương).*

Đặt $\overline{abc} = A,\; \overline{deg} = B$ ($100 \le A;\; A, B \le 999$).

Ta có:
$$1000A + B = (A + B)^2 \iff 999A = (A + B)(A + B - 1) \qquad (1)$$

Do $A \le 999$ nên $(A + B)(A + B - 1) \le 999^2$, suy ra $A + B \le 999$.

- Nếu $A + B = 999$ thì từ $(1)$ suy ra $A = 998;\; B = 1$. Từ đó: $\overline{abcdeg} = 998001$.
- Nếu $A + B < 999$. Ta có: $999 = 27 \cdot 37$. Mặt khác $((A + B), (A + B - 1)) = 1$ nên trong hai số $A + B$ và $A + B - 1$ có một số $\vdots\; 27$ và số kia $\vdots\; 37$.

*Xét trường hợp:*
$$\begin{cases} A + B \;\vdots\; 27 \\ A + B - 1 \;\vdots\; 37. \end{cases}$$

Ta có $A + B - 1 = 37m$ ($m \in \mathbb{N}^+$) hay $37m + 1 \;\vdots\; 27 \Rightarrow 10m + 1 \;\vdots\; 27 \Rightarrow 80m + 8 \;\vdots\; 27$.

Mặt khác $81m \;\vdots\; 27$. Từ đó suy ra $m - 8 \;\vdots\; 27$, hay $m = 27n + 8$ ($n \in \mathbb{N}^*$). Do đó có:
$$A + B - 1 = 37(27n + 8) = 999n + 296.$$

Nhưng $0 < A + B - 1 \le 997$ nên suy ra $A + B - 1 = 296$. Kết hợp với $(1)$ ta có: $A = 88$ (loại).

*Xét trường hợp:*
$$\begin{cases} A + B \;\vdots\; 37 \\ A + B - 1 \;\vdots\; 27. \end{cases}$$

Ta có: $A + B = 37k$ ($k \in \mathbb{N}^+$) hay $37k - 1 \;\vdots\; 27 \Rightarrow 10k - 1 \;\vdots\; 27 \Rightarrow 80k - 8 \;\vdots\; 27$.

Mặt khác $81k \;\vdots\; 27$ suy ra $k + 8 \;\vdots\; 27$ hay $k = 27r - 8$ ($r \in \mathbb{N}$).

Do đó có $A + B = 37(27r - 8) = 999r - 296$. Với $r = 1$ ta có $A + B = 703$.

Kết hợp với $(1)$ ta có $A = 494;\; B = 209$. Từ đó ta có: $\overline{abcdeg} = 494209$.

Vậy hai số có $6$ chữ số thỏa mãn đề bài là: $\overline{abcdeg} = 998001$ và $494209$.

**Nhận xét.**
1. Có rất nhiều bạn chỉ tìm được một số hoặc $998001$ hoặc $494209$.
2. Tòa soạn tuyên dương các bạn có lời giải tốt (tiêu biểu: Dương Quốc Hùng, Nguyễn Quốc Tuấn – Lào Cai; Đặng Ngọc Dương – Bắc Giang; Nguyễn Mạnh Thắng – Phú Thọ; Nguyễn Văn Giáp, Hoàng Xuân Quang – Vĩnh Phúc; Vũ Ngọc Doanh – Hà Tây; Đinh Thanh Tú – Hà Nội; Trần Thị Hải Vân – Hải Phòng; Đinh Thị Thêu – Thái Bình; Nguyễn Thị Thu Trang – Nam Định; Nguyễn Đức Tài – Thanh Hóa; Hà Nguyên Vũ – Khánh Hòa; Lâm Lễ Thuận – Lâm Đồng).

*(Tố Nguyên)*

---

### Bài T2/256
Xét các số thực dương $a, b, c$ thỏa mãn điều kiện $a + b + c = 1$. Hãy tìm giá trị nhỏ nhất của biểu thức:
$$P = \frac{1}{a^2 + b^2 + c^2} + \frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca}.$$

**Lời giải** *(của nhiều bạn).*

Áp dụng bất đẳng thức Bunhiacôpxki cho hai bộ $4$ số
$$\left(\frac{1}{\sqrt{a^2 + b^2 + c^2}};\; \frac{1}{\sqrt{ab}};\; \frac{1}{\sqrt{bc}};\; \frac{1}{\sqrt{ca}}\right)$$
và $(\sqrt{a^2 + b^2 + c^2};\; 3\sqrt{ab};\; 3\sqrt{bc};\; 3\sqrt{ca})$ ta được:
$$(1 + 3 + 3 + 3)^2 \le P\left[(a + b + c)^2 + 7(ab + bc + ca)\right] \qquad (1)$$

Do $ab + bc + ca \le \frac{1}{3}(a + b + c)^2$ nên từ $(1)$ suy ra:
$$100 \le P \cdot \frac{10}{3}(a + b + c)^2 = \frac{10}{3}P \quad (\text{vì } a + b + c = 1) \iff P \ge 30.$$

Hơn nữa, với $a = b = c = \frac{1}{3}$ thì $P = 30$. Suy ra $\min P = 30$, đạt được khi $a = b = c = \frac{1}{3}$.

**Nhận xét.**
1. TS đã nhận được lời giải của 150 bạn. Có 22 bạn cho lời giải sai và một số bạn khác cho lời giải thiếu chính xác.
2. Bài đã ra có thể được phát biểu dưới dạng tương đương sau: *"Cho $\alpha > 0$ và cho $n \in \mathbb{N}^*$. Xét $a, b, c > 0$ mà $a^n + b^n + c^n = \alpha$. Tìm giá trị nhỏ nhất của biểu thức:*
$$P = \frac{1}{a^{2n} + b^{2n} + c^{2n}} + \frac{1}{a^n b^n} + \frac{1}{b^n c^n} + \frac{1}{c^n a^n}."$$
Một số bạn ngộ nhận rằng bài toán trên là một khái quát của bài đã ra.
3. Có thể khái quát bài đã ra, theo các hướng khác nhau, để được:
   - **Bài toán 1.** Cho $n \in \mathbb{N}^*,\; n \ge 2$. Xét $n$ số thực dương $a_1, a_2, \dots, a_n$ mà $\sum_{i=1}^n a_i = 1$. Hãy tìm giá trị nhỏ nhất của biểu thức:
     $$P = \frac{1}{\sum_{i=1}^n a_i^2} + \sum_{1 \le i < j \le n} \frac{1}{a_i a_j}.$$
     *(Đáp số: $\min P = \frac{n(n^3 - n^2 + 2)}{2}$, đạt được khi $a_i = \frac{1}{n},\; \forall i = \overline{1, n}$.)*
   - **Bài toán 2.** Cho $n \in \mathbb{N}^*,\; n \ge 2$. Xét $n$ số thực dương $a_1, a_2, \dots, a_n$ mà $\sum_{i=1}^n a_i = 1$. Tìm giá trị nhỏ nhất của biểu thức:
     $$P = \frac{1}{\sum_{i=1}^n a_i^2} + \frac{1}{a_1 a_3 \dots a_n} + \frac{1}{a_1 a_2 a_4 \dots a_n} + \dots + \frac{1}{a_1 a_2 \dots a_{n-1}} + \frac{1}{a_2 a_3 \dots a_n}.$$
   - **Bài toán 3.** Cho $n \in \mathbb{N}^*,\; n \ge 2$. Xét $n$ số thực dương $a_1, a_2, \dots, a_n$ mà $\sum_{i=1}^n a_i = 1$. Tìm giá trị nhỏ nhất của biểu thức:
     $$P = \frac{1}{\sum_{i=1}^n a_i^2} + \frac{1}{a_1 a_2} + \frac{1}{a_2 a_3} + \dots + \frac{1}{a_{n-1} a_n} + \frac{1}{a_n a_1}.$$

Trong số các bạn đã đề xuất bài toán 1, chỉ có hai bạn Trần Mạnh Hà (9B, THCS Yên Lạc, Vĩnh Phúc) và Đoàn Duy Hào (9B, THCS Việt Trì, Phú Thọ) đã giải đúng bài toán đó. Trong số các bạn đề xuất các bài toán 2, 3 không có bạn nào giải đúng hai bài toán này, do thực hiện sai các biến đổi đại số hoặc ngộ nhận rằng $(a_1 + a_2 + \dots + a_n)^2 = a_1^2 + a_2^2 + \dots + a_n^2 + 2(a_1 a_2 + a_2 a_3 + \dots + a_{n-1} a_n + a_n a_1)$ (?!).

*(Nguyễn Khắc Minh)*

---

### Bài T3/256
Giải hệ phương trình:
$$\begin{cases} x^2 + y^2 = 1 \\ 125y^5 - 125y^3 + 6\sqrt{15} = 0. \end{cases}$$

**Lời giải.**

**Cách 1** *(của hơn một nửa số bạn gửi về).*

Hệ đã cho tương đương với:
$$\begin{cases} x^2 + y^2 = 1 \\ y^3(1 - y^2) = \dfrac{6\sqrt{15}}{125} \end{cases} \iff \begin{cases} x^2 = 1 - y^2 \\ y^3 x^2 = \dfrac{6\sqrt{15}}{125} \end{cases} \iff \begin{cases} x^2 = 1 - y^2 & (1) \\ y > 0 \\ y^6 x^4 = \dfrac{4 \cdot 3^3}{5^5} & (2) \end{cases}$$

Áp dụng bất đẳng thức Cô-si cho $5$ số không âm: $y^2;\; y^2;\; y^2;\; \frac{3}{2}x^2;\; \frac{3}{2}x^2$ ta có:
$$5\sqrt[5]{y^6 \cdot \frac{9}{4} x^4} \le 3(x^2 + y^2) = 3 \iff y^6 x^4 \le \frac{4 \cdot 3^3}{5^5} \qquad (3)$$

Kết hợp $(2)$ và $(3)$ thì bất đẳng thức $(3)$ trở thành đẳng thức. Lúc đó $y^2 = \frac{3}{2}x^2$. Kết hợp với $(1)$:
$$x^2 + \frac{3}{2}x^2 = 1 \iff x^2 = \frac{2}{5} \Rightarrow x = \pm\frac{\sqrt{10}}{5}.$$
Do đó $y^2 = \frac{3}{5} \iff y = \frac{\sqrt{15}}{5}$ (vì $y > 0$).

Vậy hệ có $2$ nghiệm $(x, y)$ là $\left(\frac{\sqrt{10}}{5},\; \frac{\sqrt{15}}{5}\right)$ và $\left(\frac{-\sqrt{10}}{5},\; \frac{\sqrt{15}}{5}\right)$.

**Cách 2.** Từ $125y^3 x^2 = 6\sqrt{15}$ suy ra $y > 0$. Đặt $t = y \cdot \frac{\sqrt{15}}{5} \Rightarrow t > 0$.

Khi đó $125y^5 - 125y^3 + 6\sqrt{15} = 0 \Rightarrow 3t^5 - 5t^3 + 2 = 0 \iff (t - 1)^2(3t^3 + 6t^2 + 4t + 2) = 0$.

Vì $t > 0$ nên $3t^3 + 6t^2 + 4t + 2 > 0$. Do đó $t = 1 \iff y = \frac{\sqrt{15}}{5}$.

Thay vào $(1)$ ta có $x^2 = \frac{2}{5} \iff x = \pm\frac{\sqrt{10}}{5}$. Ta cũng có hai nghiệm như cách 1.

**Nhận xét.**
1. Chỉ có 3 bạn do tính toán sai nên tìm nghiệm sai. Một bạn lí luận như sau: *"Với $t = \frac{y}{\sqrt{5}}$ thì $15t^3(1 - 15t^2) = 15 \cdot \left(\frac{1}{5}\right)^3 \left[1 - 15 \cdot \left(\frac{1}{5}\right)^2\right]$. Đồng nhất hai vế (?) ta có $t = \frac{1}{5}$!"* — Từ cách viết trên chỉ suy ra $t = \frac{1}{5}$ là *một trong những* giá trị của $t$ thỏa mãn phương trình mà thôi!
2. Nhiều bạn do không đặt thêm ẩn phụ nên biến đổi khá "mệt nhọc" với các căn thức.
3. Tòa soạn tuyên dương các bạn trình bày tốt (tiêu biểu: Phạm Ngọc Anh – Nam Định; Phạm Ngọc Long – Hà Tây; Kim Đình Thái – Vĩnh Phúc; Lê Tâm – Hà Tĩnh; Nguyễn Văn Chinh – Bắc Giang; Nguyễn Đức Tài – Thanh Hóa; Chu Tiến Dũng – Sơn La; Nguyễn Hoa Cương, Trần Trung Dung – Khánh Hòa; Đỗ Ngọc Kiên, Lê Quang Huy – Hải Phòng; Hoàng Minh Dũng – Quảng Bình; Trần Minh Tùng – Đồng Tháp...).
4. Một số bạn tổng quát bài toán nhưng không thật thú vị. Bạn Dương Văn Trung (lớp 9/8, THCS Nguyễn Văn Cừ) đã dùng đạo hàm xét hàm số $f(y) = 125y^5 - 125y^3 + 6\sqrt{15}$ để chỉ ra nghiệm duy nhất $y = \frac{\sqrt{15}}{5}$ (đây là kiến thức của các anh chị lớp 12!).

*(Lê Thống Nhất)*

---

### Bài T4/256
Cho tam giác $ABC$ ($AB < AC$). $AD, AE$ và $AM$ tương ứng là phân giác trong, phân giác ngoài và trung tuyến của tam giác $ABC$. Đường tròn ngoại tiếp tam giác $ADM$ cắt đường thẳng $AB$ và đường thẳng $AC$ tương ứng tại $I$ và $K$. Đường tròn ngoại tiếp tam giác $AEM$ cắt đường thẳng $AB$ và đường thẳng $AC$ tương ứng tại $J$ và $H$. Gọi $P$ và $Q$ tương ứng là trung điểm của $HJ$ và $IK$. Hãy tính góc $PMQ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/260/figures/fig-04-t4-256.svg' | relative_url }}" alt="Hình vẽ minh họa Bài T4/256">
  <figcaption>Hình vẽ Bài T4/256</figcaption>
</figure>

**Lời giải.**

Sử dụng tính chất góc nội tiếp ta có (có thể $I, H$ không thuộc cạnh $AB, AC$):
$$\angle MKI = \angle MHJ \quad (\text{cùng bằng hoặc cùng bù với } \angle MAI);$$
$$\angle MIK = \angle MJH \quad (\text{cùng bằng hoặc cùng bù với } \angle MAK).$$

Từ đó $\triangle MIK \sim \triangle MJH \Rightarrow \frac{MK}{MH} = \frac{KI}{HJ} = \frac{KQ}{HP}$.

Do đó $\triangle MKQ \sim \triangle MHP \Rightarrow \angle KMQ = \angle HMP \Rightarrow \angle PMQ = \angle HMK \qquad (1)$

Mặt khác $\angle MKH = \angle ADE$ và $\angle MHK = \angle AED$. So sánh các góc của hai tam giác $MKH$ và $ADE$, suy ra $\angle HMK = \angle EAD \qquad (2)$.

Từ $(1)$ và $(2)$ ta có $\angle PMQ = \angle EAD = 90^\circ$.

**Nhận xét.**
1. Đa số các bạn giải bài này bằng cách chứng minh rằng: nếu $I, K$ nằm cùng phía đối với đường thẳng $BC$ thì $MQ \parallel AD$; nếu $H, J$ nằm khác phía đối với đường thẳng $BC$ thì $MP \parallel AE$ (Bài T4/243 (9/1997) có lời giải ở số 247 (1/1998)).
2. Lời giải nêu trên không cần sử dụng đến các điều kiện $AD, AE$ và $AM$ tương ứng là phân giác trong, phân giác ngoài và trung tuyến của $\triangle ABC$, do đó bài toán có thể phát biểu lại như sau:
   *"Cho tam giác $ADE$ có $\angle DAE = \alpha$ và trên đường thẳng $DE$ lấy điểm $M$ (khác $D, E$). Vẽ các đường tròn ngoại tiếp $\triangle AMD$ và $\triangle AME$. Một cát tuyến qua $A$ cắt đường tròn $(AMD)$ tại $I$ và cắt đường tròn $(AME)$ tại $J$. Cát tuyến thứ hai qua $A$ cắt đường tròn $(AMD)$ tại $K$ và cắt đường tròn $(AME)$ tại $H$. Gọi $P, Q$ lần lượt là trung điểm của $JH$ và $IK$. Chứng minh rằng $\angle PMQ = \alpha$."*
3. Các bạn đã nêu nhận xét như trên sau khi giải: Tô Thùy Linh (Hà Nội), Trần Văn Giáp (Bắc Ninh), Chu Ngọc Hưng (Hải Dương), Đỗ Ngọc Kiên và Vũ Hoàng Hiệp (Hải Phòng), Nguyễn Việt Hà (Thanh Hóa), Hoàng Đăng Giang (Quảng Trị).
4. Tòa soạn tuyên dương nhiều bạn có lời giải đúng và gọn đến từ Phú Thọ, Hà Nội, Bắc Ninh, Hải Dương, Hải Phòng, Hà Nam, Nam Định, Quảng Ngãi, Bình Định, Khánh Hòa, An Giang.

*(Việt Hải)*

---

### Bài T5/256
Cho ngũ giác lồi $ABCDE$. Gọi $M$ là giao điểm $AC$ và $BE$, $N$ là giao điểm $BD$ và $AC$, $P$ là giao điểm của $CE$ và $BD$, $Q$ là giao điểm $AD$ và $CE$, và $R$ là giao điểm của $BE$ và $AD$. Hãy so sánh diện tích của ngũ giác $MNPQR$ và tổng diện tích của $5$ tam giác $MAB, NBC, PCD, QDE$ và $RAE$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/260/figures/fig-04-t5-256.svg' | relative_url }}" alt="Hình vẽ minh họa Bài T5/256">
  <figcaption>Hình vẽ Bài T5/256: Ngũ giác lồi $ABCDE$ và ngũ giác bên trong $MNPQR$</figcaption>
</figure>

**Lời giải.**

Giả sử $S_{ABC} = \min\{S_{ABC}, S_{BCD}, S_{CDE}, S_{DEA}, S_{ABE}\}$.

Ta có:
$$S_{ABCDE} < S_{EAD} + S_{EDC} + S_{ABCQ}.$$

Vì $Q$ nằm trên đoạn $EC$ mà $S_{ABE} \ge S_{ABC}$ nên $S_{ABE} \ge S_{ABQ}$.

Tương tự ta có $S_{DCB} \ge S_{BQC}$.

Do đó $S_{ABCQ} = S_{QAB} + S_{QCB} \le S_{ABE} + S_{BCD} < S_{ABE} + S_{BCD} + S_{ABC}$.

Từ đó:
$$S_{ABCDE} < S_{ABC} + S_{ABE} + S_{AED} + S_{ECD} + S_{BCD}.$$

Vậy:
$$S_{MNPQR} < S_{AMB} + S_{BNC} + S_{CPD} + S_{DQE} + S_{AER}.$$

**Nhận xét.** Tòa soạn tuyên dương các bạn giải tốt bài này đến từ Phú Thọ, Vĩnh Phúc, Hải Dương, Hải Phòng, Hà Nội, Nam Định, Thanh Hóa, Quảng Trị, Quảng Ngãi, Đồng Nai.

*(Vũ Kim Thủy)*

---

## Các lớp THPT

### Bài T6/256
Cho số nguyên dương $s$ và cho $s$ số nguyên tố đôi một khác nhau $p_1, p_2, \dots, p_s$. Cho $k_1, k_2, \dots, k_s$ là các số nguyên dương. Đặt $m = p_1^{k_1} p_2^{k_2} \dots p_s^{k_s}$. Chứng minh rằng:
$$\frac{1 - p_1^{k_1+1}}{1 - p_1} \cdot \frac{1 - p_2^{k_2+1}}{1 - p_2} \cdots \frac{1 - p_s^{k_s+1}}{1 - p_s} < m(\ln m + 1).$$

**Lời giải** *(của bạn Trần Tuấn Anh, 11 Toán, Lê Quý Đôn, Nha Trang, Khánh Hòa).*

Ký hiệu $\delta(n)$ là tổng các ước số của $n$. Dễ dàng chứng minh rằng
$$\delta(p^k) = 1 + p + \dots + p^k = \frac{1 - p^{k+1}}{1 - p}$$
và $\delta(n)$ là hàm nhân tính (nghĩa là $\delta(a, b) = \delta(a)\delta(b)$ nếu $(a, b) = 1$). Thành thử:
$$\delta(m) = \frac{1 - p_1^{k_1+1}}{1 - p_1} \cdots \frac{1 - p_s^{k_s+1}}{1 - p_s}.$$

Mặt khác nếu $d_1, d_2, \dots, d_l$ là tất cả các ước của $m$ thì $\frac{m}{d_1}, \dots, \frac{m}{d_l}$ cũng là tất cả các ước của $m$. Vậy:
$$\delta(m) = m\left(\frac{1}{d_1} + \dots + \frac{1}{d_l}\right) \le m\left(1 + \frac{1}{2} + \dots + \frac{1}{m}\right) \qquad (1)$$

Lại có $\displaystyle\int_{n-1}^{n} \frac{dx}{x} > \int_{n-1}^{n} \frac{dx}{n} = \frac{1}{n}$.

Vậy:
$$\ln m = \int_1^m \frac{dx}{x} = \int_1^2 \frac{dx}{x} + \int_2^3 \frac{dx}{x} + \dots + \int_{m-1}^m \frac{dx}{x} > \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{m} \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra $\delta(m) < m(1 + \ln m)$.

**Nhận xét.** Tòa soạn tuyên dương các bạn có lời giải tốt đến từ Thừa Thiên–Huế, TP Hồ Chí Minh, Hà Nội, Hải Dương, Quảng Trị, Vĩnh Phúc, Hà Đông, Nghệ An. Hai bạn Cao Thế Thụ (Vĩnh Phúc) và Đinh Thanh Thường (Nghệ An) có một cách giải khác với cách giải đã nêu ở trên (chứng minh trực tiếp, không thông qua hàm $\delta(n)$).

*(Đặng Hùng Thắng)*

---

### Bài T7/256
Dãy các hàm số $\{f_n(x)\}_{n=0}^\infty$ thỏa mãn đồng thời các điều kiện:
- i) $f_n(x) : (0; +\infty) \to (0; +\infty),\; \forall n \in \mathbb{N}$
- ii) $f_0(x) = x,\; \forall x \in (0; +\infty)$
- iii) $f_{n+1}(x) = \sqrt{x^2 + 6f_n(x)},\; \forall x \in (0; +\infty)$ và $\forall n \in \mathbb{N}$.

a) Chứng minh rằng với mỗi $n = 1, 2, 3, \dots$ tồn tại duy nhất số $x_n \in (0; +\infty)$ thỏa mãn $f_n(x_n) = 2x_n$.

b) Chứng minh rằng $\{x_n\}_{n=1}^\infty$ là dãy số tăng và $\lim_{n \to +\infty} x_n = 4$.

**Lời giải.**

Trước hết ta có các nhận xét sau, chứng minh bằng quy nạp theo $n = 0, 1, 2, \dots$:

1. $f_n(x)$ là hàm số liên tục, $f_n(x) > 0\; \forall x \in (0; +\infty)$.
2. $f_n(x)$ là hàm số tăng, $f_n(4) < 8$ (vì $f_{n+1}(4) = \sqrt{16 + 6f_n(4)} < \sqrt{16 + 6 \cdot 8} = 8$).
3. $\dfrac{f_{n+1}(x)}{x}$ là hàm số giảm (ở đây ta sử dụng công thức $\dfrac{f_{n+1}(x)}{x} = \sqrt{1 + 6 \cdot \dfrac{f_n(x)}{x} \cdot \dfrac{1}{x}}$).

Ta có:
$$f_1(x_1) = \sqrt{x_1^2 + 6x_1} = 2x_1 \iff x_1 = 2.$$
$$f_2(x_1) = \sqrt{x_1^2 + 6f_1(x_1)} = \sqrt{x_1^2 + 12x_1} > 2x_1 \quad (\text{do } x_1 = 2 < 4).$$

Như vậy $\dfrac{f_2(x_1)}{x_1} > 2$. Mặt khác từ nhận xét (2) có $\dfrac{f_2(4)}{4} < 2$.

Do đó theo tính chất của hàm số liên tục thì tồn tại $x_2 \in (x_1, 4)$ mà $f_2(x_2) = 2x_2$ ($x_2$ duy nhất do có nhận xét (3)).

Hoàn toàn tương tự tồn tại duy nhất $x_3 \in (x_2, 4)$ mà $f_3(x_3) = 2x_3$, tồn tại duy nhất $x_4 \in (x_3, 4)$...

Như vậy $2 = x_1 < x_2 < x_3 < \dots < 4$.

Đặt $\alpha = \lim_{n \to +\infty} x_n$, ta có ngay $\alpha \le 4$.

Lại theo nhận xét (2):
$$2x_{n+1} = f_{n+1}(x_{n+1}) > f_{n+1}(x_n) = \sqrt{x_n^2 + 6f_n(x_n)} = \sqrt{x_n^2 + 12x_n}.$$

Chuyển qua giới hạn $n \to +\infty$, suy ra $2\alpha \ge \sqrt{\alpha^2 + 12\alpha} \Rightarrow \alpha \ge 4$.

Vậy $\alpha = 4$. Bài toán đã được chứng minh.

**Nhận xét.**
1. Bạn Đinh Thanh Thường (10A, PTTH Hermann Gmeiner, Vinh, Nghệ An) có nhận xét đúng: ta không nên tách thành hai câu a) và b) do chúng có quan hệ chặt chẽ với nhau trong chứng minh trên.
2. Một số bạn đã lạm dụng đạo hàm để chứng minh các nhận xét (2) và (3) trong khi chỉ cần nhận xét đơn giản: tổng của hai hàm số tăng là một hàm số tăng; tích của hai hàm số dương, giảm là một hàm số giảm.
3. Tòa soạn tuyên dương các bạn có lời giải tốt đến từ Hà Nội, Hà Tây, Hải Dương, Vĩnh Phúc, Quảng Bình, Vĩnh Long.

*(Nguyễn Minh Đức)*

---

### Bài T8/256
Xét tam giác $ABC$. Hãy tìm giá trị nhỏ nhất của biểu thức:
$$T = \cotg A + \cotg B + \cotg C + \tg\frac{A}{2} + \tg\frac{B}{2} + \tg\frac{C}{2}.$$

**Lời giải** *(của nhiều bạn).*

Trong tam giác $ABC$ có thể thấy dễ dàng rằng:
$$\cotg A \cdot \cotg B + \cotg B \cdot \cotg C + \cotg C \cdot \cotg A = 1 \qquad (1)$$
$$\tg\frac{A}{2} \cdot \tg\frac{B}{2} + \tg\frac{B}{2} \cdot \tg\frac{C}{2} + \tg\frac{C}{2} \cdot \tg\frac{A}{2} = 1 \qquad (2)$$

Áp dụng $(a + b + c)^2 \ge 3(ab + bc + ca)$, từ $(1)$ và $(2)$ ta có:
$$\cotg A + \cotg B + \cotg C \ge \sqrt{3},$$
$$\tg\frac{A}{2} + \tg\frac{B}{2} + \tg\frac{C}{2} \ge \sqrt{3}.$$

Suy ra $T \ge 2\sqrt{3}$. Đẳng thức đạt được khi $\triangle ABC$ là tam giác đều. Vậy giá trị nhỏ nhất của $T$ là $2\sqrt{3}$.

**Nhận xét.**
1. Rất nhiều bạn giải được bài toán này và bằng rất nhiều cách khác nhau. Nhiều bạn phát biểu và giải bài toán tổng quát.
2. Tòa soạn tuyên dương đông đảo các bạn có lời giải tốt, ngắn gọn và trình bày sáng sủa đến từ Quảng Ngãi, Hòa Bình, Thái Nguyên, Nghệ An, Thanh Hóa, Khánh Hòa, Vĩnh Phúc, TP Hồ Chí Minh, Quảng Nam, Quảng Bình, Thừa Thiên–Huế, Hà Tĩnh, Hải Phòng, Hải Dương, Vũng Tàu.

*(Vũ Đình Hòa)*

---

### Bài T9/256
Gọi $M, N$ và $P$ lần lượt là trung điểm các cạnh $BC, CA$ và $AB$ của tam giác $ABC$. Dựng ra phía ngoài tam giác các đoạn thẳng $PD$ và $NE$ sao cho $PD \perp AB,\; PD = AB$ và $NE \perp AC,\; NE = AC$. Từ điểm $D$ dựng đoạn thẳng $DF$ song song và cùng hướng với $BC$ sao cho $DF = \dfrac{BC}{2}$. Chứng minh:
1. $EF \perp AM$;
2. $BC^2 + EF^2 = 2(AB^2 + AC^2)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/260/figures/fig-04-t9-256.svg' | relative_url }}" alt="Hình vẽ minh họa Bài T9/256">
  <figcaption>Hình vẽ Bài T9/256</figcaption>
</figure>

**Lời giải 1.**

1) Theo giả thiết $\overrightarrow{DF} = \overrightarrow{PN} \left(= \frac{1}{2}\overrightarrow{BC}\right)$ nên $DPNF$ là một hình bình hành, và do đó $\overrightarrow{NF} = \overrightarrow{PD}$.

Dựng $\overrightarrow{AE'} = \overrightarrow{NE}$ và $\overrightarrow{AF'} = \overrightarrow{PD}$; thế thì $AE' = AC,\; AE' \perp AC,\; AF' = AB,\; AF' \perp AB$ đồng thời dễ thấy rằng tam giác $AE'F'$ là ảnh của tam giác $NEF$ trong phép tịnh tiến theo vectơ $\vec{v} = \overrightarrow{NA}$. Suy ra: $EF \parallel E'F'$ và $EF = E'F'$.

Giả sử $\triangle ABC$ có hướng dương, quay tam giác $AE'F'$ xung quanh đỉnh $A$ một góc $+90^\circ$; thế thì $E'$ đến vị trí $C'$, đối xứng với $C$ qua $A$, $F'$ đến trùng với $B$ và ta được: $BC' \perp F'E',\; BC' = F'E',\; BC' \parallel AM,\; BC' = 2AM$ (vì $AM$ là đường trung bình của tam giác $CBC'$). Từ đó suy ra: $EF \perp AM$ và $EF = 2AM$.

2) Theo định lý thứ nhất về đường trung tuyến, trong tam giác $ABC$ ta có hệ thức:
$$AB^2 + AC^2 = 2AM^2 + \frac{BC^2}{2}, \quad \text{hay là } BC^2 + 4AM^2 = 2(AB^2 + AC^2).$$
Nhưng $2AM = EF$, từ đó ta được hệ thức cần tìm:
$$BC^2 + EF^2 = 2(AB^2 + AC^2).$$

**Lời giải 2** *(dựa theo Nguyễn Duy Tân, 12A1, PTTH chuyên Vĩnh Phúc và một số bạn khác).*

Theo cách dựng (giả thiết) thì $\overrightarrow{DF} = \frac{1}{2}\overrightarrow{BC} = \overrightarrow{PN}$. Bởi vậy:
$$\overrightarrow{EF} = \overrightarrow{EN} + \overrightarrow{NP} + \overrightarrow{PD} + \overrightarrow{DF} = \overrightarrow{EN} + \overrightarrow{PD}.$$

Giả sử $\triangle ABC$ có hướng dương và kí hiệu $Q_{90^\circ}$ là phép quay vectơ góc $+90^\circ$; thế thì $Q_{90^\circ}(\overrightarrow{PD}) = \overrightarrow{AB}$ và $Q_{90^\circ}(\overrightarrow{EN}) = \overrightarrow{AC}$. Từ đó ta được:
$$Q_{90^\circ}(\overrightarrow{EF}) = Q_{90^\circ}(\overrightarrow{EN} + \overrightarrow{PD}) = Q_{90^\circ}(\overrightarrow{EN}) + Q_{90^\circ}(\overrightarrow{PD}) = \overrightarrow{AC} + \overrightarrow{AB} = 2\overrightarrow{AM}.$$
Vậy $EF \perp AM$ và $EF = 2AM$.

**Lời giải 3** *(dựa theo Trần Quang Khải, 10C, PTTH Nhị Chiểu, Kinh Môn, Hải Dương và một số bạn khác — chỉ vận dụng kiến thức hình học lớp 8 và không phải vẽ thêm đường phụ).*

Theo cách dựng thì $DPNF$ là một hình bình hành, do đó $NF = AB,\; NF \perp AB,\; NF \perp NM$. Lại có $EN \perp AN$, từ đó ta được:
$$\angle ANM = \angle ENF \qquad (1)$$
Mặt khác:
$$\frac{NA}{NE} = \frac{NM}{NF} \left(= \frac{1}{2}\right) \qquad (2)$$
Từ $(1)$ và $(2)$ suy ra $\triangle ANM \sim \triangle ENF$ với tỉ số đồng dạng $k = \frac{1}{2}$.

Do đó $\angle MAN = \angle FEN$ và $\frac{AM}{EF} = \frac{1}{2}$, hay $EF = 2AM$. Nhưng $AN \perp EN$ nên $AM \perp EF$, đpcm.

**Nhận xét.** Bài toán nhận được 396 lời giải gửi đến tòa soạn, trong đó có khá đông các bạn đang học THCS. Tòa soạn tuyên dương các bạn có lời giải tốt đến từ Hà Nội, Hà Tây, Hải Dương, Nam Định, Vĩnh Phúc, Yên Bái, Thanh Hóa, Nghệ An, Quảng Bình, Quảng Nam, Bình Định.

*(Nguyễn Đăng Phát)*

---

### Bài T10/256
Cho tứ diện $OABC$ có góc tam diện đỉnh $O$ là tam diện vuông. Tìm tập hợp các điểm $M$ trong không gian thỏa mãn điều kiện:
$$MA^2 + MB^2 + MC^2 = 3MO^2.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/260/figures/fig-04-t10-256.svg' | relative_url }}" alt="Hình vẽ minh họa Bài T10/256">
  <figcaption>Hình vẽ Bài T10/256: Tứ diện vuông $OABC$ với tâm mặt cầu ngoại tiếp $I$ và trọng tâm $G$</figcaption>
</figure>

**Lời giải.**

Gọi $I$ là tâm mặt cầu ngoại tiếp tứ diện $OABC$, $G$ là trọng tâm tam giác $ABC$ (xem hình vẽ). Vì góc tam diện đỉnh $O$ là tam diện vuông nên $O, G, I$ thẳng hàng và $\overrightarrow{IO} = \frac{3}{2}\overrightarrow{GO}$.

Ta thấy:
$$\begin{aligned}
MA^2 + MB^2 + MC^2 = 3MO^2 &\iff (\overrightarrow{MI} + \overrightarrow{IA})^2 + (\overrightarrow{MI} + \overrightarrow{IB})^2 + (\overrightarrow{MI} + \overrightarrow{IC})^2 = 3(\overrightarrow{MI} + \overrightarrow{IO})^2 \\
&\iff 2\overrightarrow{MI}(\overrightarrow{IA} + \overrightarrow{IB} + \overrightarrow{IC}) + IA^2 + IB^2 + IC^2 = 6\overrightarrow{MI}\cdot\overrightarrow{IO} + 3IO^2.
\end{aligned}$$

Vì $IA = IB = IC = IO$ và $\overrightarrow{IA} + \overrightarrow{IB} + \overrightarrow{IC} = 3\overrightarrow{IG}$ nên đẳng thức trên tương đương với:
$$6\overrightarrow{MI}\cdot\overrightarrow{IG} = 6\overrightarrow{MI}\cdot\overrightarrow{IO} \iff \overrightarrow{MI}(\overrightarrow{IG} - \overrightarrow{IO}) = 0 \iff \overrightarrow{MI}\cdot\overrightarrow{OG} = 0 \iff MI \perp OG$$
$\iff M$ thuộc mặt phẳng $(\alpha)$ qua $I$, vuông góc với $OG$.

**Kết luận:** Quỹ tích cần tìm là mặt phẳng $(\alpha)$ xác định như trên.

**Nhận xét.**
1. 25 bạn có 3 kiểu kết luận quỹ tích sai như sau: tập hợp chỉ có một điểm, tập hợp là đường thẳng, hoặc tập hợp là mặt cầu.
2. Khá nhiều bạn cho lời giải ngắn gọn bằng phương pháp tọa độ.
3. Giả thiết "góc tam diện đỉnh $O$ là tam diện vuông" không phải là giả thiết cốt yếu đối với bài toán. Tuy nhiên nhờ giả thiết này, quỹ tích của điểm $M$ xác định một cách "đẹp đẽ" hơn.
4. Nhiều bạn không biết trình bày lời giải theo phương án "thuận, đảo đồng thời" như trên.
5. Một số bạn nhận thấy bài toán này chỉ là trường hợp đặc biệt của bài toán sau: *"Cho các điểm $A_i$ ($1 \le i \le n$) và các số không đồng thời bằng không $\alpha_i$ ($1 \le i \le n$) thỏa mãn điều kiện $\sum_{1 \le i \le n} \alpha_i = 0$. Tìm quỹ tích những điểm $M$ sao cho $\sum_{1 \le i \le n} \alpha_i MA_i^2 = k$, $k$ là một hằng số cho trước."*

*(Nguyễn Minh Hà)*

---

## Các đề Vật lý

### Bài L1/256
Từ đỉnh $C$ một tháp hình bán cầu bán kính $R = 15\text{ m}$, vật $M$ trượt xuống không ma sát, không vận tốc đầu (hình vẽ). Cùng lúc đó cách chân $B$ của tháp $20\text{ m}$ một xe đang tiến về chân tháp với vận tốc không đổi $v_1 = 36\text{ km/h}$. Hỏi vật có rơi vào xe không? Lấy $g = 10\text{ m/s}^2$. Lực cản không khí không đáng kể.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/260/figures/fig-04-l1-256.svg' | relative_url }}" alt="Hình vẽ minh họa Bài L1/256">
  <figcaption>Hình vẽ Bài L1/256: Vật $M$ trượt trên tháp hình bán cầu bán kính $R$</figcaption>
</figure>

**Hướng dẫn giải.**

Khi vật còn chuyển động trên tháp, áp dụng định luật II Niutơn suy ra áp lực của vật lên tháp:
$$N = P\cos\alpha - \frac{mv^2}{R}.$$

Tại $A$ vật rời tháp thì $N = 0$, suy ra $v_0^2 = gR\cos\alpha_0$. Mặt khác, áp dụng định luật bảo toàn cơ năng ta có $v_0^2 = 2gR(1 - \cos\alpha_0)$.

Từ đó rút ra $\cos\alpha_0 = \frac{2}{3} \Rightarrow \alpha_0 \approx 0{,}841\text{ rad}$, và $v_0 = 10\text{ m/s}$. Thời gian vật chuyển động trên tháp:
$$t_1 > \frac{\wideparen{CA}}{v_0} = \frac{R\alpha_0}{v_0} \Rightarrow t_1 > 1{,}26\text{ s}.$$

Khi vật rời tháp chuyển động của vật giống như chuyển động của vật ném xiên xuống với vận tốc đầu $v_0$ hợp với phương ngang góc $\alpha_0$ và có độ lớn $v_0 = 10\text{ m/s}$; và $A$ cách đất $h = R(1 - \cos\alpha_0) = 5\text{ m}$. Từ các phương trình chuyển động của vật theo phương ngang và theo phương thẳng đứng, rút ra: vật rơi đến điểm $D$ cách $B$ $1{,}9\text{ m}$ và thời gian rơi từ $A$ đến $D$ là $t_2 = 0{,}85\text{ s}$. Như vậy thời gian vật đi từ $C$ đến $D$ là $t = t_1 + t_2 > 1{,}26 + 0{,}85 = 2{,}11\text{ s}$. Trong khi đó, trong thời gian $2{,}11\text{ s}$, xe đi được $l_1 = v_1 \cdot 2{,}11 = 21{,}1\text{ m}$, nghĩa là xe đã đi đến $B$ trước khi vật chạm đất: **vật không thể rơi vào xe**.

**Nhận xét.** Các em có lời giải đúng: Lê Cường (Bo 11A, khối chuyên lí, ĐHKHTN–ĐHQG Hà Nội); Đào Anh Đức (11 Lí, PTTH Phan Bội Châu, Nghệ An).

*(Mai Anh)*

---

### Bài L2/256
Mạch điện mắc như hình vẽ. Cho $R = 50\,\Omega;\; C = \dfrac{2}{\pi} \cdot 10^{-4}\text{ F};\; R_{AB} = 100\,\Omega$; vôn kế có điện trở vô cùng lớn; $U_{MN} = 200\sin 100\pi t\text{ (V)}$. Tìm vị trí con chạy $Q$ để $U_{PQ}$ vuông pha với $U_{MN}$ và xác định số chỉ vôn kế lúc đó.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/260/figures/fig-04-l2-256-circuit.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/256">
  <figcaption>Sơ đồ mạch điện Bài L2/256</figcaption>
</figure>

**Hướng dẫn giải.**

Dùng phương pháp giản đồ vectơ:
$$Z_C = 50\,\Omega = R, \quad \text{suy ra } U_C = U_R.$$

Ta có $U_{MQ}$ và $U_{QN}$ cùng pha, còn $U_C$ trễ pha góc $\frac{\pi}{2}$ so với $U_R$. Chọn vectơ $\overrightarrow{I_1}$ (dòng điện qua $AB$) làm trục gốc, vẽ $\overrightarrow{U}_{MQ}$ và $\overrightarrow{U}_{QN}$ (cùng pha với $i$); sau đó vẽ $QP \perp MN$ sao cho $MP = PN$ và $MP \perp PN$ (xem hình).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/260/figures/fig-04-l2-256-vector.svg' | relative_url }}" alt="Giản đồ vectơ Bài L2/256">
  <figcaption>Giản đồ vectơ Bài L2/256</figcaption>
</figure>

Suy ra tam giác $PMN$ là tam giác vuông cân. Từ đó ta có: $U_{MQ} = U_{QN} \Rightarrow R_{AQ} = R_{QB}$; **$Q$ ở giữa $AB$**.

Ngoài ra:
$$U_{PQ} = \frac{U_{MN}}{2} = \frac{200}{\sqrt{2} \cdot 2} = 50\sqrt{2}\text{ V}.$$

Vậy vôn kế chỉ $50\sqrt{2} \approx 70{,}7\text{ V}$.

**Nhận xét.** Tòa soạn tuyên dương nhiều em có lời giải gọn và đúng đến từ Vĩnh Phúc, Trà Vinh, Hải Phòng, Hà Nội, Thanh Hóa, Nghệ An, Yên Bái, Đắc Lắc, Đà Nẵng, Phú Yên, Long An, Bắc Ninh, Hòa Bình, Bình Thuận, Bà Rịa – Vũng Tàu.

*(Mai Anh)*
