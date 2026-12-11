---
layout: thtt_article
title: "Giải bài Cuộc thi kỉ niệm 40 năm Tạp chí Toán học và Tuổi trẻ"
slug: "10-cuoc-thi-ki-niem-40-nam-tap-chi-thtt"
section: "Cuộc thi kỉ niệm 40 năm THTT"
author: "Vũ Kim Thủy, Nguyễn Anh Dũng, Đặng Thanh Hải, Hồ Quang Vinh"
issue: 327
month: "09"
year: 2004
magazine_pages: "20–22"
pages: "20–22"
lang: vi
permalink: /thtt/327/10-cuoc-thi-ki-niem-40-nam-tap-chi-thtt/
---

### Bài T5/THCS

*Giải phương trình $x + \sqrt{5 + \sqrt{x - 1}} = 6$.*

**Lời giải.** Điều kiện để phương trình có nghĩa: $1 \le x \le 6$ (1).

Đặt $y = \sqrt{x - 1}$, $y \ge 0$ (2) thì phương trình trở thành: $y^2 + \sqrt{5 + y} = 5$ (3).

$$y^4 - 10y^2 - y + 20 = 0 \iff (y^2 + y - 4)(y^2 - y - 5) = 0.$$

Giải ra có:

$$y_1 = \frac{-1 - \sqrt{17}}{2}; \quad y_2 = \frac{-1 + \sqrt{17}}{2}; \quad y_3 = \frac{1 + \sqrt{21}}{2}; \quad y_4 = \frac{1 - \sqrt{21}}{2}.$$

Loại $y_1$ và $y_4$ vì trái điều kiện (2). Thay $y_2, y_3$ vào (2) được:

$$x_1 = \frac{11 - \sqrt{17}}{2}; \quad x_2 = \frac{13 + \sqrt{21}}{2}.$$

Loại $x_2$ vì trái điều kiện (1). Thử lại thấy $x_1$ đúng. Vậy phương trình có nghiệm duy nhất $x = \dfrac{11 - \sqrt{17}}{2}$.

*Nhận xét.* 1) Có thể biến đổi từ (3) bằng cách sau: Đặt $u = \sqrt{5 + y} \ge 0$. Từ đó và (3) có $\begin{cases} u^2 - y = 5 \\ y^2 + u = 5 \end{cases}$. Suy ra $y^2 + y - u^2 - u = 0$. PT này có hai nghiệm $y = u$ và $y = -u - 1 < 0$ trái với (2). Suy ra $y^2 - y - 5 = 0$ (hoặc $y^2 + y - 4 = 0$ sau khi biến đổi tương ứng). Giải ra được $y_1, y_2$ như trên.

*Vũ Kim Thủy*

---

### Bài T6/THCS

*Tìm giá trị nhỏ nhất của biểu thức*

$$P = \frac{a^3}{b^2} + \frac{b^3}{c^2} + \frac{c^3}{a^2} + 27\left(\frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca}\right)$$

*trong đó $a, b, c$ là các số dương thỏa mãn $a + b + c \le 3$.*

**Lời giải.** Từ giả thiết và áp dụng bất đẳng thức Cô-si, ta được:

$$3 \ge a + b + c \ge 3\sqrt[3]{abc} \Rightarrow \sqrt[3]{abc} \le 1 \Rightarrow abc \le 1 \quad (1)$$

Do đó:

$$\frac{a^3}{b^2} + \frac{b^3}{c^2} + \frac{c^3}{a^2} + \frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca} \ge 6\sqrt[6]{\frac{1}{abc}} \ge 6 \quad (2)$$

$$\frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca} \ge 3 \cdot 3\sqrt[3]{\frac{1}{(abc)^2}} \quad \text{— cụ thể: } \frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca} \ge 3\sqrt[3]{\frac{1}{(abc)^2}} \ge 3 \quad (3)$$

Ta được:

$$P = \left(\frac{a^3}{b^2} + \frac{b^3}{c^2} + \frac{c^3}{a^2} + \frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca}\right) + 26\left(\frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca}\right) \ge 6 + 26 \cdot 3 = 84 \quad (4)$$

Dấu bằng trong bất đẳng thức (1) xảy ra khi $\begin{cases} a = b = c \\ a + b + c = 3 \end{cases} \iff a = b = c = 1$. Khi đó cũng có dấu bằng trong mỗi BĐT (2), (3), (4).

Vậy $\min P = 84$ và giá trị đó đạt được khi $a = b = c = 1$.

*Nhận xét.* Sau khi chứng minh bất đẳng thức $abc \le 1$, một số bạn đã áp dụng BĐT Cô-si cho 84 số gồm $\dfrac{a^3}{b^2}, \dfrac{b^3}{c^2}, \dfrac{c^3}{a^2}$, 27 số $\dfrac{1}{ab}$, 27 số $\dfrac{1}{bc}$ và 27 số $\dfrac{1}{ca}$. Từ đó được BĐT $P \ge 84$.

*Nguyễn Anh Dũng*

---

### Bài T5/THPT

*Dãy số $(u_n)$ ($n = 1, 2, 3, \dots$) thỏa mãn các điều kiện sau với mọi $n = 1, 2, 3, \dots$:*

1) $u_n = u_{n+2004}$;
2) $\displaystyle\sum_{i=1}^{2n} u_i \le 0$;
3) $\displaystyle\sum_{i=1}^{2n-1} u_i \ge 0$.

*Chứng minh rằng $|u_{2003}| \ge |u_{2004}|$.*

**Lời giải.** Đặt $S_k = \displaystyle\sum_{i=1}^{k} u_i$, $k = 1, 2, \dots$

Với mọi $n \in \mathbb{N}^*$, ta có:

$$\begin{cases} u_{2n} = S_{2n} - S_{2n-1} \le 0 \\ u_{2n-1} = S_{2n-1} - S_{2n-2} \ge 0 \end{cases}$$

(Do $S_{2n} \le 0, S_{2n-1} \ge 0$ với mọi $n = 1, 2, \dots$ theo GT) $\Rightarrow \begin{cases} u_{2004} \le 0 \\ u_{2003} \ge 0 \end{cases} \Rightarrow |u_{2003}| \ge |u_{2004}| \iff u_{2003} + u_{2004} \ge 0$.

Mặt khác ta có: $0 \le S_{2004 \cdot n + 1} = n S_{2004} + u_1$ (do $u_n = u_{n+2004}$ với mọi $n \in \mathbb{N}^*$ theo GT)

$$\Rightarrow -\frac{u_1}{n} \le S_{2004} \le 0 \Rightarrow \lim_{n \to +\infty}\left(-\frac{u_1}{n}\right) \le S_{2004} \le 0 \Rightarrow S_{2004} = 0$$

(do $\lim_{n \to +\infty}\dfrac{-u_1}{n} = 0$) $\Rightarrow u_{2003} + u_{2004} = S_{2004} - S_{2002} = -S_{2002} \ge 0$ (đpcm).

Đẳng thức xảy ra $\iff S_{2002} = 0$.

*Nhận xét.* Phần đông các bạn không chỉ ra đẳng thức xảy ra khi nào.

*Đặng Thanh Hải*

---

### Bài T6/THPT

*Cho đa giác đều $n$ cạnh $A_1A_2\dots A_n$ nội tiếp đường tròn đơn vị. Chứng minh rằng với điểm $M$ bất kì ta có (coi $A_{n+1}$ trùng với $A_1$):*

$$\sum_{i=1}^{n} MA_i \cdot MA_{i+1} \ge n.$$

**Lời giải.**

#### Trường hợp 1: $n = 3$

**Bổ đề:** *Giả sử $M$ là một điểm bất kì nằm trong mặt phẳng chứa tam giác $ABC$ ($BC = a, AC = b, AB = c$). Khi đó ta có bất đẳng thức*

$$a \cdot MA^2 + b \cdot MB^2 + c \cdot MC^2 \ge abc.$$

*Đẳng thức xảy ra khi và chỉ khi $M$ trùng với tâm $I$ đường tròn nội tiếp $\triangle ABC$.*

Thật vậy, từ $(a\overrightarrow{MA} + b\overrightarrow{MB} + c\overrightarrow{MC})^2 \ge 0$:

$$\Rightarrow a^2 MA^2 + b^2 MB^2 + c^2 MC^2 + 2ab\overrightarrow{MA} \cdot \overrightarrow{MB} + 2ac\overrightarrow{MA} \cdot \overrightarrow{MC} + 2bc\overrightarrow{MB} \cdot \overrightarrow{MC} \ge 0$$
$$\Rightarrow a^2 MA^2 + b^2 MB^2 + c^2 MC^2 + ab(MA^2 + MB^2 - AB^2) + ac(MA^2 + MC^2 - AC^2) + bc(MB^2 + MC^2 - BC^2) \ge 0$$
$$\Rightarrow (a + b + c)(a MA^2 + b MB^2 + c MC^2) \ge abc(a + b + c) \Rightarrow \text{đpcm.}$$

Đẳng thức xảy ra khi và chỉ khi $a\overrightarrow{MA} + b\overrightarrow{MB} + c\overrightarrow{MC} = \vec{0} \iff (a + b + c)\overrightarrow{MI} + a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \vec{0} \iff (a + b + c)\overrightarrow{MI} = \vec{0} \iff M \equiv I$.

Trở lại bài toán, đặt $f(M) = MA_1 \cdot MA_2 + MA_1 \cdot MA_3 + MA_2 \cdot MA_3$. Ta chứng minh $f(M) \ge 3$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/327/figures/ct40-t6-h1.svg' | relative_url }}" alt="Hình 1 — Phân chia bốn miền I, II, III, IV đối với tam giác đều A1A2A3">
  <figcaption>Hình 1</figcaption>
</figure>

Xét các khả năng sau: $M$ nằm trong miền chứa đường tròn bàng tiếp góc $A_1$ (miền I); $M$ nằm trong miền góc nhọn của góc $A_1$ không chứa $A_2A_3$ (miền II); $M$ nằm trên đoạn $A_2A_3$ (miền III); $M$ nằm ở miền trong tam giác đều $A_1A_2A_3$ cạnh $a = \sqrt{3}$ (miền IV).

- Nếu $M$ thuộc miền I thì ta có $f(M) > f(M_1)$ ($M_1$ là hình chiếu của $M$ lên $A_2A_3$).
- Nếu $M$ thuộc miền II thì $f(M) > f(A_1) = 3$.
- Nếu $M$ thuộc miền III, đặt $MA_2 = x$ thì theo định lí hàm số côsin:

$$f(M) = x(a - x) + a\sqrt{a^2 + x^2 - ax} \ge a^2 \quad (\text{do } 0 \le x \le a)$$

hay $f(M) \ge (\sqrt{3})^2 = 3$. Đẳng thức xảy ra khi $x = 0$ hoặc $x = a$, hay $M$ trùng với $A_2$ hoặc $M$ trùng với $A_3$.

- Nếu $M$ thuộc miền IV (hình 2), trên các tia $MA_1, MA_2, MA_3$ lần lượt lấy các điểm $B_1, B_2, B_3$ sao cho $MA_1 \cdot MB_1 = MA_2 \cdot MB_2 = MA_3 \cdot MB_3 = a^2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/327/figures/ct40-t6-h2.svg' | relative_url }}" alt="Hình 2 — Dựng tam giác B1B2B3 khi M nằm trong tam giác đều A1A2A3">
  <figcaption>Hình 2</figcaption>
</figure>

Lúc đó $MB_1 = \dfrac{a^2}{MA_1}$, $MB_2 = \dfrac{a^2}{MA_2}$, $MB_3 = \dfrac{a^2}{MA_3}$. Do $\triangle MA_1A_2 \sim \triangle MB_2B_1$ nên $\dfrac{B_1B_2}{A_1A_2} = \dfrac{MB_1}{MA_2} = \dfrac{a^2}{MA_1 \cdot MA_2} \Rightarrow B_1B_2 = \dfrac{a^3}{MA_1 \cdot MA_2}$; tương tự $B_2B_3 = \dfrac{a^3}{MA_2 \cdot MA_3}$, $B_3B_1 = \dfrac{a^3}{MA_3 \cdot MA_1}$.

Sử dụng bổ đề trên cho $\triangle B_1B_2B_3$ và điểm $M$ ta được:

$$B_2B_3 \cdot MB_1^2 + B_3B_1 \cdot MB_2^2 + B_1B_2 \cdot MB_3^2 \ge B_2B_3 \cdot B_3B_1 \cdot B_1B_2$$

hay

$$\frac{a^7}{MA_1^2 \cdot MA_2 \cdot MA_3} + \frac{a^7}{MA_2^2 \cdot MA_3 \cdot MA_1} + \frac{a^7}{MA_3^2 \cdot MA_1 \cdot MA_2} \ge \frac{a^9}{MA_1^2 \cdot MA_2^2 \cdot MA_3^2}$$

$$\Rightarrow MA_1 \cdot MA_2 + MA_2 \cdot MA_3 + MA_3 \cdot MA_1 \ge a^2 = 3.$$

Đẳng thức xảy ra khi $M$ là tâm tam giác đều $A_1A_2A_3$.

#### Trường hợp 2: $n \ge 4$

Gọi $O$ là tâm đường tròn đơn vị đã cho, lúc đó vì $OA_i = OA_{i+1} = 1$ ($i = 1, 2, \dots, n$), nên:

$$\sum_{i=1}^{n} MA_i \cdot MA_{i+1} = \sum_{i=1}^{n} (MA_i \cdot OA_i)(MA_{i+1} \cdot OA_{i+1}) \ge \sum_{i=1}^{n} (\overrightarrow{MA_i} \cdot \overrightarrow{OA_i})(\overrightarrow{MA_{i+1}} \cdot \overrightarrow{OA_{i+1}})$$
$$= \sum_{i=1}^{n} \left[(\overrightarrow{MO} + \overrightarrow{OA_i}) \cdot \overrightarrow{OA_i}\right]\left[(\overrightarrow{MO} + \overrightarrow{OA_{i+1}}) \cdot \overrightarrow{OA_{i+1}}\right] = \sum_{i=1}^{n} (1 + \overrightarrow{MO} \cdot \overrightarrow{OA_i})(1 + \overrightarrow{MO} \cdot \overrightarrow{OA_{i+1}})$$
$$= \sum_{i=1}^{n} \left[MO^2 \cdot \overrightarrow{OA_i} \cdot \overrightarrow{OA_{i+1}} + \overrightarrow{MO}(\overrightarrow{OA_i} + \overrightarrow{OA_{i+1}}) + 1\right] = n + 2\overrightarrow{MO}\sum_{i=1}^{n}\overrightarrow{OA_i} + \sum_{i=1}^{n} MO^2 \cdot \cos\widehat{A_iOA_{i+1}}$$
$$= n + n \cdot MO^2 \cos\left(\frac{2\pi}{n}\right) \quad (1) \quad \left(\text{vì } \sum_{i=1}^{n}\overrightarrow{OA_i} = \vec{0}\right).$$

Do $n \ge 4 \Rightarrow \cos\left(\dfrac{2\pi}{n}\right) \ge 0$. Từ (1) suy ra $\displaystyle\sum_{i=1}^{n} MA_i \cdot MA_{i+1} \ge n$. Đẳng thức xảy ra khi $M$ trùng với điểm $O$. Bài toán được chứng minh hoàn toàn.

*Nhận xét.* Một số bạn sử dụng công cụ *số phức* hoặc tính chất của *tích ngoài hai véctơ* trong hình học phẳng để giải bài toán này. Tuy nhiên các công cụ đó là quá mạnh, chưa cần thiết.

*Hồ Quang Vinh*
