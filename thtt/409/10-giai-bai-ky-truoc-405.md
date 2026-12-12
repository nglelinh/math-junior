---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 405)"
slug: "10-giai-bai-ky-truoc-405"
section: "Giải bài kì trước"
author: "Tòa soạn & Các tác giả giải bài"
issue: 409
month: "07"
year: 2011
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/409/10-giai-bai-ky-truoc-405/
---

*(Ghi chú: Bản scan gốc của số 409 bị khuyết trang 18 — chứa lời giải Bài T1/405 và phần đầu Bài T2/405. Dưới đây giữ trọn vẹn từ phần tiếp theo của Bài T2/405 trên trang 19 đến hết Bài L2/405 trên trang 26.)*

### Bài T2/405 *(tiếp từ trang 18)*

$$\widehat{NAP} = \widehat{BAC} - \widehat{BAN} - \widehat{CAP} = 96^\circ - 18^\circ - 18^\circ = 60^\circ.$$

Suy ra tam giác $APN$ đều, do đó $NP = NA = AP = NB$.

Hai tam giác $ABC$ và $ANP$ cân tại $A$, có cùng tia phân giác của góc $A$, đồng thời là trung trực của các cạnh $BC$ và $NP$, do đó $NP \parallel BC \Rightarrow \widehat{NPB} = \widehat{PBC}$ (so le trong), mà $\widehat{NPB} = \widehat{NBP}$ (do tam giác $NBP$ cân) nên $\widehat{NBP} = \widehat{PBC}$. Do $\widehat{NBC} = 42^\circ - 18^\circ = 24^\circ$ nên $\widehat{PBC} = 12^\circ$, suy ra tia $BP$ trùng tia $BM$ $(**)$.

Từ $(*)$ và $(**)$ suy ra $P$ trùng $M$. Vậy $MA = MC$. $\square$

**Nhận xét.** 1) Đây là bài toán khá quen thuộc và có nhiều cách giải. Nhưng không có nhiều bạn tham gia giải. Có thể tổng quát hóa bài toán trên như sau: *Cho tam giác $ABC$ cân tại $A$, có $\widehat{BAC} = \alpha$ ($60^\circ < \alpha < 120^\circ$). Lấy điểm $K$ ở trong tam giác sao cho $\widehat{KCB} = 120^\circ - \alpha$, $\widehat{KBC} = 60^\circ - \dfrac{\alpha}{2} = \dfrac{1}{2}\widehat{KCB}$. Chứng minh rằng $KA = KC$.*
2) Các bạn có lời giải tốt: Phạm Ngọc Khánh (Phú Thọ), Phạm Văn Nhiệm, Nguyễn Hiền Linh, Vũ Trung Hoa (Vĩnh Phúc), Nguyễn Thúy Phượng, Cao Thị Thúy Điểm, Trần Thị Mỹ Linh (Quảng Ngãi), Đỗ Nguyễn Vĩnh Huy (TP. Hồ Chí Minh). — *Nguyễn Xuân Bình*

---

### Bài T3/405
*Tìm giá trị lớn nhất của biểu thức $P = \max\{a, b, c\} - \min\{a, b, c\}$, trong đó $a, b, c$ là các số thực thỏa mãn điều kiện*

$$a + b + c = a^3 + b^3 + c^3 - 3abc = 2. \tag{1}$$

**Lời giải.** Do vai trò của $a, b, c$ trong bài toán là bình đẳng nên không mất tính tổng quát ta có thể giả sử $a \ge b \ge c$. Khi đó $P = a - c \ge 0$.

Sử dụng $(1)$ và hằng đẳng thức quen thuộc $a^3 + b^3 + c^3 - 3abc = (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca)$ ta được $a^2 + b^2 + c^2 - ab - bc - ca = 1$.

Lại vì $a + b + c = 2$ nên $4(a^2 + b^2 + c^2 - ab - bc - ca) = (a + b + c)^2 \Leftrightarrow a^2 + b^2 + c^2 - 2ab - 2bc - 2ca = 0$.

Suy ra

$$P^2 = (a - c)^2 = b(-b + 2a + 2c) = b(4 - 3b) = -3\left(b - \frac{2}{3}\right)^2 + \frac{4}{3} \le \frac{4}{3} \quad (\text{do } a + c = 2 - b).$$

Do đó $P \le \dfrac{2\sqrt{3}}{3}$. Đẳng thức xảy ra khi và chỉ khi

$$\begin{cases} a + b + c = 2 \\ a - c = \dfrac{2\sqrt{3}}{3} \\ b = \dfrac{2}{3} \end{cases} \Leftrightarrow \begin{cases} a = \dfrac{2 + \sqrt{3}}{3} \\ b = \dfrac{2}{3} \\ c = \dfrac{2 - \sqrt{3}}{3}. \end{cases}$$

Vậy giá trị lớn nhất của $P$ là $\dfrac{2\sqrt{3}}{3}$ khi $(a; b; c)$ là hoán vị của bộ số $\left(\dfrac{2 + \sqrt{3}}{3}; \dfrac{2}{3}; \dfrac{2 - \sqrt{3}}{3}\right)$. $\square$

**Nhận xét.** 1) Có thể chứng minh $0 \le a, b, c \le \dfrac{4}{3}$ $(2)$ và đánh giá $P^2 = b(4 - 3b) = \dfrac{1}{3} \cdot 3b(4 - 3b) \le \dfrac{1}{3}\left(\dfrac{3b + 4 - 3b}{2}\right)^2 = \dfrac{4}{3}$. Khi có $(2)$, một số bạn đã suy ra $P \le \dfrac{4}{3}$ và kết luận ngay $\max P = \dfrac{4}{3}$ — điều này không đúng vì bộ số đạt $P = \dfrac{4}{3}$ không thỏa mãn $(1)$.
2) Các bạn có lời giải tốt: Trần Thị Lan Hương (Vĩnh Phúc), Nguyễn Đức Nguyên, Nguyễn Tất Khánh, Lê Hồng Đức, Trương Công Phú (Nghệ An). — *Trần Hữu Nam*

---

### Bài T4/405
*Giải phương trình*

$$21x - 25 + 2\sqrt{x - 2} = 19\sqrt{x^2 - x + 2} + \sqrt{x + 1}.$$

*(Lưu ý: trong lời giải và biểu thức dưới căn là $\sqrt{x^2 - x - 2} = \sqrt{(x + 1)(x - 2)}$).*

**Lời giải.** Đặt $a = \sqrt{x + 1}$; $b = \sqrt{x - 2}$ ($a \ge 0, b \ge 0$), ta có $21x - 25 = 6(x + 1) + 15(x - 2) - 1 = 6a^2 + 15b^2 - 1$; $\sqrt{x^2 - x - 2} = \sqrt{(x + 1)(x - 2)} = ab$.

Phương trình đã cho trở thành

$$6a^2 + 15b^2 - 1 + 2b = 19ab + a \tag{1}$$

$$\Leftrightarrow (2a - 3b - 1)(3a - 5b + 1) = 0 \Leftrightarrow \left[\begin{aligned} &a = \frac{3b + 1}{2} \\ &a = \frac{5b - 1}{3}. \end{aligned}\right.$$

- Với $a = \dfrac{3b + 1}{2}$ thì $2\sqrt{x + 1} = 3\sqrt{x - 2} + 1 \Leftrightarrow 4x + 4 = 9x - 17 + 6\sqrt{x - 2} \Leftrightarrow 6\sqrt{x - 2} = 21 - 5x \Leftrightarrow \begin{cases} x \le \dfrac{21}{5} \\ 25x^2 - 246x + 513 = 0 \end{cases} \Leftrightarrow x = 3$.
- Với $a = \dfrac{5b - 1}{3}$ thì $3\sqrt{x + 1} + 1 = 5\sqrt{x - 2} \Leftrightarrow 9x + 10 + 6\sqrt{x + 1} = 25x - 50 \Leftrightarrow 3\sqrt{x + 1} = 8x - 30 \Leftrightarrow \begin{cases} x \ge \dfrac{15}{4} \\ 64x^2 - 489x + 891 = 0 \end{cases} \Leftrightarrow x = \dfrac{297}{64}$.

Vậy tập nghiệm của phương trình đã cho là $S = \left\{3; \dfrac{297}{64}\right\}$. $\square$

**Nhận xét.** 1) Để tìm mối liên hệ giữa $a$ và $b$, có thể coi $(1)$ là PT bậc hai ẩn $a$: $6a^2 - (19b + 1)a + 15b^2 - 2b + 1 = 0$ có $\Delta = (b - 5)^2$.
2) Tuyên dương bạn Trần Hồng Quân (Thái Bình) có lời giải tốt. — *Phạm Thị Bạch Ngọc*

---

### Bài T5/405
*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ có $\widehat{BAC} = 60^\circ$, $AK$ là phân giác của góc $BAC$ ($K$ thuộc đường tròn $(O)$). Gọi $F$ là trung điểm của $AK$, tia $OF$ cắt đường cao $CE$ của tam giác $ABC$ tại $H$. Chứng minh rằng $BH$ vuông góc với $AC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/409/figures/10-t5-405.svg' | relative_url }}" alt="Hình vẽ Bài T5/405">
  <figcaption>Hình vẽ Bài T5/405</figcaption>
</figure>

**Lời giải.** *(Theo bạn Lê Hồng Đức, 9B, THCS Lý Nhật Quang, Đô Lương, Nghệ An).*

Ta chứng minh cho trường hợp tam giác $ABC$ nhọn, vị trí các điểm như hình vẽ. Các trường hợp còn lại được chứng minh tương tự.

Trong đường tròn $(O)$ ta có $\widehat{BOC} = 2\widehat{BAC} = 120^\circ$, suy ra $\widehat{OBC} = \widehat{OCB} = 30^\circ$ (do $OB = OC$) $(1)$.

Mặt khác $OF \perp AK$ (vì $F$ là trung điểm của dây $AK$), suy ra tứ giác $AEHF$ nội tiếp, do đó

$$\widehat{OHC} = \widehat{BAK} = \frac{1}{2}\widehat{BAC} = 30^\circ. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra $\widehat{OHC} = \widehat{OBC}$ nên tứ giác $OHBC$ nội tiếp, do đó $\widehat{BHC} = \widehat{BOC} = 120^\circ$.

Từ đó $\widehat{ABH} = \widehat{BHC} - \widehat{BEH} = 120^\circ - 90^\circ = 30^\circ \Rightarrow \widehat{ABH} + \widehat{BAC} = 90^\circ \Rightarrow BH \perp AC$. $\square$

**Nhận xét.** 1) Ngoài cách giải trên, một số bạn chứng minh tứ giác $AHKO$ là hình thoi, suy ra $AH \parallel OK \Rightarrow AH \perp BC$ hay $H$ là trực tâm tam giác $ABC$.
2) Khi tam giác $ABC$ đều thì $O \equiv F$, bạn Vũ Tuấn Anh (Nam Định) đề xuất sửa câu *"Gọi $F$ là trung điểm... tại $H$"* thành *"Đường thẳng qua $O$ vuông góc với $AK$ cắt đường cao $CE$ của tam giác $ABC$ tại $H$"*, đồng thời nhận ra kết quả: *"Trong tam giác có một góc bằng $60^\circ$, tâm đường tròn ngoại tiếp đối xứng với trực tâm qua đường phân giác góc $60^\circ$ đó."*
3) Tuyên dương các bạn có lời giải ngắn gọn từ Vĩnh Phúc, Hà Nam, Thái Bình, Thanh Hóa, Nghệ An, Quảng Ngãi, Hậu Giang, Đồng Nai, Ninh Thuận, Đồng Tháp, Bà Rịa – Vũng Tàu, TP. Hồ Chí Minh. — *Phan Thị Minh Nguyệt*

---

### Bài T6/405
*Tìm giá trị nhỏ nhất của biểu thức*

$$P = \left(5a + \frac{2}{b + c}\right)^3 + \left(5b + \frac{2}{c + a}\right)^3 + \left(5c + \frac{2}{a + b}\right)^3$$

*trong đó $a, b, c$ là các số thực dương thỏa mãn điều kiện $a^2 + b^2 + c^2 = 3$.*

**Lời giải.** Áp dụng BĐT Cauchy cho các số dương, ta có

$$5a + \frac{2}{b + c} = a + a + a + a + a + \frac{2}{b + c} \ge 6\sqrt[6]{\frac{2a^5}{b + c}},$$

do đó $\left(5a + \dfrac{2}{b + c}\right)^3 \ge 216\sqrt{\dfrac{2a^5}{b + c}} = \dfrac{216\sqrt{2}a^4}{a\sqrt{ab + ac}}$.

Tương tự $\left(5b + \dfrac{2}{c + a}\right)^3 \ge \dfrac{216\sqrt{2}b^4}{b\sqrt{bc + ba}}$; $\left(5c + \dfrac{2}{a + b}\right)^3 \ge \dfrac{216\sqrt{2}c^4}{c\sqrt{ca + cb}}$.

Sử dụng BĐT quen thuộc $\dfrac{a^2}{x} + \dfrac{b^2}{y} + \dfrac{c^2}{z} \ge \dfrac{(a + b + c)^2}{x + y + z}$, suy ra

$$P \ge 216\sqrt{2}\left(\frac{a^4}{a\sqrt{ab + ac}} + \frac{b^4}{b\sqrt{bc + ba}} + \frac{c^4}{c\sqrt{ca + cb}}\right) \ge \frac{216\sqrt{2}(a^2 + b^2 + c^2)^2}{a\sqrt{ab + ac} + b\sqrt{bc + ba} + c\sqrt{ca + cb}}.$$

Áp dụng BĐT Bunyakovsky ta có

$$a\sqrt{ab + ac} + b\sqrt{bc + ba} + c\sqrt{ca + cb} \le \sqrt{(a^2 + b^2 + c^2)(2ab + 2bc + 2ca)} = \sqrt{6(ab + bc + ca)} \le \sqrt{6(a^2 + b^2 + c^2)} = 3\sqrt{2}.$$

Vậy $P \ge 648$. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$. $\square$

**Nhận xét.** 1) Bài toán tổng quát: Chứng minh $\left(ma + \dfrac{n}{b + c}\right)^p + \left(mb + \dfrac{n}{c + a}\right)^p + \left(mc + \dfrac{n}{a + b}\right)^p \ge 3\left(m\sqrt{\dfrac{k}{3}} + \dfrac{n\sqrt{3}}{2\sqrt{k}}\right)^p$ với $a, b, c > 0$, $a^2 + b^2 + c^2 = k$, $m, n, p, k \in \mathbb{N}$ ($p \ge 2$).
2) Tuyên dương các bạn có lời giải ngắn gọn từ Thanh Hóa, Vĩnh Long, Nghệ An, Hà Tĩnh, Hà Nội, Bắc Ninh, Đồng Nai. — *Nguyễn Thanh Hồng*

---

### Bài T7/405
*Cho tứ diện $OABC$ có $OA, OB, OC$ vuông góc với nhau từng đôi một. Gọi $OH$ là đường cao hạ từ đỉnh $O$ của tứ diện và $R$ là bán kính đường tròn ngoại tiếp tam giác $ABC$. Chứng minh rằng $OH \le \dfrac{R\sqrt{2}}{2}$. Đẳng thức xảy ra khi nào?*

**Lời giải.** Đặt $OA = a$; $OB = b$; $OC = c$. Ta có $V_{OABC} = \dfrac{1}{3}OH \cdot S_{ABC} = \dfrac{1}{6}abc$, suy ra

$$OH = \frac{abc}{2S_{ABC}}. \tag{1}$$

Mặt khác

$$S_{ABC} = \frac{AB \cdot BC \cdot CA}{4R} = \frac{\sqrt{a^2 + b^2}\cdot\sqrt{b^2 + c^2}\cdot\sqrt{c^2 + a^2}}{4R} \ge \frac{\sqrt{2ab}\cdot\sqrt{2bc}\cdot\sqrt{2ac}}{4R}.$$

Do đó $S_{ABC} \ge \dfrac{\sqrt{2}abc}{2R}$ $(2)$. Từ $(1)$ và $(2)$ ta thấy $OH \le \dfrac{R\sqrt{2}}{2}$. Đẳng thức xảy ra khi và chỉ khi $a = b = c$, hay $OABC$ là tứ diện vuông cân tại $O$. $\square$

**Nhận xét.** Tuyên dương các bạn có lời giải gọn từ Vĩnh Phúc, Phú Thọ, Hải Phòng, Hải Dương, Hà Nam, Nam Định, Thái Bình, Nghệ An, Quảng Nam, Bình Định, Đồng Nai, Hậu Giang, Bến Tre, TP. Hồ Chí Minh. — *Hồ Quang Vinh*

---

### Bài T8/405
*a) Hãy tính số các hoán vị khác nhau của từ **TOANHOCTUOITRE**.*
*b) Hỏi rằng trong số các hoán vị ở a) có bao nhiêu hoán vị có cụm **TTT** (ba chữ T liền nhau)?*
*c) Hỏi có bao nhiêu hoán vị ở a) không có hai chữ **T** đứng cạnh nhau?*

**Lời giải.** Trước hết ta chứng minh rằng: Số hoán vị của một từ gồm $n$ chữ cái mà trong đó chữ cái thứ $i$ xuất hiện $k_i$ lần với $i \in \{1, 2, \dots, n\}$ là

$$P(k_1, k_2, \dots, k_n) = \frac{(k_1 + k_2 + \dots + k_n)!}{k_1!k_2!\dots k_n!}. \tag{1}$$

Thật vậy, có tất cả $(k_1 + k_2 + \dots + k_n)$ vị trí trong từ gồm các chữ cái nói trên. Trong $(k_1 + k_2 + \dots + k_n)!$ hoán vị của các chữ cái thì số từ lặp lại do hoán vị chữ cái thứ $i$ với nhau là $k_i!$ lần với $i \in \{1, 2, \dots, n\}$. Từ đó suy ra $(1)$.

a) Trong từ "TOANHOCTUOITRE" có $14$ chữ cái gồm $3$ chữ **T**, $3$ chữ **O** và $8$ chữ cái còn lại đôi một khác nhau (khác **T** và **O**). Sử dụng $(1)$, ta được số hoán vị khác nhau phải tìm là $P(3, 3, 1, 1, 1, 1, 1, 1, 1, 1) = \dfrac{14!}{3!3!}$.

b) Để có cụm "TTT" (ba chữ **T** liền nhau) ta thực hiện thủ thuật "buộc" $3$ chữ **T** lại với nhau và coi nó như một chữ cái mới. Khi đó trong từ trên còn $12$ vị trí với $3$ chữ **O** và $9$ vị trí còn lại tương ứng với các chữ cái đôi một khác nhau (khác **O**). Số hoán vị phải tìm là $P(3, 1, 1, 1, 1, 1, 1, 1, 1, 1) = \dfrac{12!}{3!}$.

c) Để tính số hoán vị của **TOANHOCTUOITRE** sao cho không có hai chữ **T** đứng cạnh nhau, trước hết ta tính số hoán vị mà trong đó không có chữ **T**, nghĩa là các hoán vị của "OANHOCUOIRE". Có tất cả $11$ vị trí, trong đó có $3$ chữ **O** và $8$ chữ cái còn lại đôi một khác nhau. Số hoán vị là $P(3, 1, 1, 1, 1, 1, 1, 1, 1) = \dfrac{11!}{3!}$.

Tương ứng với mỗi hoán vị trên, ta chọn $3$ trong số $12$ vị trí khác nhau cho $3$ chữ **T** (bao gồm vị trí đầu, cuối và $10$ vị trí xen giữa $11$ chữ cái của mỗi hoán vị đó), số cách chọn vị trí cho $3$ chữ **T** là $C_{12}^3$.

Vậy số hoán vị mà trong đó không có hai chữ **T** đứng cạnh nhau là $\dfrac{11!}{3!} \cdot C_{12}^3 = 110 \cdot \dfrac{12!}{3!3!}$. $\square$

**Nhận xét.** Tuyên dương các bạn có lời giải tốt: Nguyễn Trung Hiếu (Hà Nội), Trần Văn Đạt (Nam Định), Nguyễn Thị Thanh Yên (Hải Dương), Vương Nhật Quân, Chu Tự Tài (Nghệ An), Phạm Tiến Dũng (Hà Tĩnh). — *Nguyễn Anh Dũng*

---

### Bài T9/405
*Giả sử $k$ là số nguyên dương, $\alpha$ là số thực bất kì. Tìm giới hạn của dãy số $(a_n)$ với*

$$a_n = \frac{[1^k \cdot \alpha] + [2^k \cdot \alpha] + \dots + [n^k \cdot \alpha]}{n^{k+1}} \quad (n = 1, 2, \dots),$$

*ở đây kí hiệu $[x]$ là số nguyên lớn nhất không vượt quá $x$.*

**Lời giải.** *(Theo bạn Trần Quang Trí, 11T-L, THPT Lê Quý Đôn, Bình Định).*

Ta có $x - 1 < [x] \le x$. Do đó

$$\frac{\alpha(1^k + 2^k + \dots + n^k)}{n^{k+1}} - \frac{1}{n^k} < a_n \le \frac{\alpha(1^k + 2^k + \dots + n^k)}{n^{k+1}}. \tag{1}$$

Ta có $\dfrac{1^k + 2^k + \dots + n^k}{n^{k+1}} = \dfrac{1}{n}\displaystyle\sum_{i=1}^n \left(\frac{i}{n}\right)^k = \dfrac{1}{n}\displaystyle\sum_{i=1}^n f\left(\frac{i}{n}\right)$ ở đó $f(x) = x^k$.

Theo định lí cơ bản của tích phân ta có

$$\lim_{n \to +\infty} \frac{1^k + 2^k + \dots + n^k}{n^{k+1}} = \int_0^1 f(x)\,\mathrm{d}x = \int_0^1 x^k\,\mathrm{d}x = \frac{1}{k + 1}. \tag{2}$$

Từ $(1)$ và $(2)$ áp dụng nguyên lí kẹp ta có $\lim a_n = \dfrac{\alpha}{k + 1}$. $\square$

**Nhận xét.** 1) Để chứng minh $(2)$, một số bạn chứng minh $\dfrac{1}{k + 1} < \dfrac{1^k + 2^k + \dots + n^k}{n^{k+1}} < \dfrac{(n + 1)^{k+1} - 1}{(k + 1)n^{k+1}}$ hoặc dùng định lí Stolz (nằm ngoài chương trình phổ thông).
2) Tuyên dương các bạn có lời giải tốt từ Hà Nội, Bắc Giang, Hà Nam, Hải Dương, Hưng Yên, Nghệ An, Quảng Nam, Tiền Giang. — *Đặng Hùng Thắng*

---

### Bài T10/405
*Tìm tất cả các hàm số $f: \mathbb{N}^* \to \mathbb{N}^*$ thỏa mãn đồng thời các điều kiện sau:*
*i) $f$ tăng thực sự;*
*ii) $f(f(n)) = 4n + 9$ với mọi $n \in \mathbb{N}^*$;*
*iii) $f(f(n) - n) = 2n + 9$ với mọi $n \in \mathbb{N}^*$.*

**Lời giải.** *(Theo đa số các bạn).*

Từ điều kiện iii) suy ra $f(f(2n) - 2n) = 4n + 9, \; \forall n \in \mathbb{N}^*$ $(1)$. Sử dụng ii), từ $(1)$ ta thu được $f(f(2n) - 2n) = f(f(n)), \; \forall n \in \mathbb{N}^*$ $(2)$.

Do $f$ tăng thực sự trên $\mathbb{N}^*$ nên từ $(2)$ suy ra $f(2n) - 2n = f(n), \; \forall n \in \mathbb{N}^*$ hay $f(2n) = f(n) + 2n, \; \forall n \in \mathbb{N}^*$ $(3)$.

Giả sử $\exists n_0 \in \mathbb{N}^*$ sao cho $f(n_0 + 1) = f(n_0) + 1$ thì suy ra $f(n_0) - n_0 = f(n_0 + 1) - (n_0 + 1)$ hay $f(f(n_0) - n_0) = f(f(n_0 + 1) - (n_0 + 1))$, mà theo iii) thì $2n_0 + 9 = 2n_0 + 11$, mâu thuẫn.

Vậy nên $f(n + 1) \ne f(n) + 1, \; \forall n \in \mathbb{N}^*$, do $f$ tăng thực sự trên $\mathbb{N}^*$ nên $f(n + 1) \ge f(n) + 2, \; \forall n \in \mathbb{N}^*$. Do đó

$$f(n) + 2n = f(2n) \ge f(2n - 1) + 2 \ge f(2n - 2) + 4 \ge \dots \ge f(n + 1) + (2n - 2) \ge f(n) + 2n,$$

suy ra $f(n + 1) = f(n) + 2, \; \forall n \in \mathbb{N}^*$. Vậy dãy $\{f(n)\}$ là cấp số cộng với công sai là $2$ nên $f(n) = 2(n - 1) + f(1)$.

Thế vào ii) $f(f(n)) = 4n + 9$, ta thu được $4n + 9 = 2(2(n - 1) + f(1) - 1) + f(1)$, suy ra $f(1) = 5$. Vậy nên $f(n) = 2n + 3$. Thử lại, ta thấy $f(n) = 2n + 3$ thỏa mãn bài ra. $\square$

**Nhận xét.** Tuyên dương các bạn có lời giải đúng từ Bắc Giang, Vĩnh Phúc, Hải Dương, Hải Phòng, Nam Định, Hưng Yên, Thái Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Cần Thơ, Đồng Nai, Hậu Giang, Quảng Nam, Quảng Trị, Phú Yên. — *Nguyễn Văn Mậu*

---

### Bài T11/405
*Có tồn tại số tự nhiên $n$ ($n \ge 1$) sao cho đa thức*

$$f(x) = 1 + 4x + 4x^2 + \dots + 4x^{2n} \quad (n \ge 2)$$

*bằng bình phương của một đa thức khác hay không?*

**Lời giải.** *(Theo một số bạn học sinh).* Ta có

$$\begin{aligned}
f\left(-\frac{1}{2}\right) &= 1 + 4\left(\left(-\frac{1}{2}\right) + \left(-\frac{1}{2}\right)^2 + \dots + \left(-\frac{1}{2}\right)^{2n}\right) \\
&= -3 + 4\left(1 + \left(-\frac{1}{2}\right) + \left(-\frac{1}{2}\right)^2 + \dots + \left(-\frac{1}{2}\right)^{2n}\right) \\
&= -3 + 4 \cdot \frac{1 - \left(-\dfrac{1}{2}\right)^{2n+1}}{1 - \left(-\dfrac{1}{2}\right)} = -3 + \frac{8}{3}\left(1 + \frac{1}{2^{2n+1}}\right) \\
&\le -3 + \frac{8}{3} + \frac{8}{3}\cdot\frac{1}{2^5} \quad (\text{do } n \ge 2) = \frac{1}{12} - \frac{1}{3} < 0.
\end{aligned}$$

Bởi vậy không có số tự nhiên $n \ge 2$ nào thỏa mãn đa thức $f(x)$ bằng bình phương của một đa thức khác. $\square$

**Nhận xét.** Tuyên dương các bạn: Trương Giang Khang (Bắc Ninh), Phan Đức Minh (Hải Phòng), Lê Thị Lan Anh (Thanh Hóa), Phạm Tuấn Anh (Quảng Nam). — *Nguyễn Minh Đức*

---

### Bài T12/405
*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$ và $A'$ là điểm cố định trên $(O)$. $P$ là điểm di chuyển trên $BC$, $K$ thuộc $AC$ sao cho $PK$ luôn song song với một đường thẳng $d$ cố định. Đường tròn ngoại tiếp tam giác $APK$ cắt đường tròn $(O)$ tại điểm thứ hai $E$. $AE$ cắt $BC$ tại $M$. $A'P$ cắt đường tròn $(O)$ tại điểm thứ hai $N$. Chứng minh đường thẳng $MN$ luôn đi qua một điểm cố định khi $P$ thay đổi.*

**Lời giải. Cách 1.** *(Theo bạn Phan Đức Minh, 12A15, THPT Thái Phiên, Hải Phòng).*

Kí hiệu $(XYZ)$ là đường tròn đi qua ba điểm $X, Y, Z$; $(XYZT)$ là đường tròn đi qua bốn điểm $X, Y, Z, T$. Lấy điểm $X$ thuộc $(O)$ sao cho $XA' \parallel BC$; gọi $Y$ là giao điểm thứ hai của $BC$ và đường tròn $(AKP)$; $Z$ là giao điểm thứ hai của $XY$ và đường tròn $(O)$ (h.1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/409/figures/10-t12-405-h1.svg' | relative_url }}" alt="Hình 1 — Lời giải Cách 1 Bài T12/405">
  <figcaption>Hình 1</figcaption>
</figure>

Đương nhiên điểm $X$ cố định. Vì $Y, A, P, K$ cùng thuộc một đường tròn và $PK \parallel d$ nên $(YA, BC) \equiv (YA, YP) \equiv (KA, KP) \equiv (AC, d) \pmod{\pi}$. Từ đó, chú ý rằng điểm $A$ cố định và các đường thẳng $BC, AC, d$ cố định, suy ra điểm $Y$ cố định. Từ đó điểm $Z$ cố định.

Mặt khác, vì $N, A', Z, X$ cùng thuộc một đường tròn và $XA' \parallel YP$ nên

$$(NP, NZ) \equiv (NA', NZ) \equiv (XA', XZ) \equiv (YP, XZ) \pmod{\pi}.$$

Suy ra $N, P, Z, Y$ cùng thuộc một đường tròn. Ta thấy $NZ$ là trục đẳng phương của các đường tròn $(NPYZ), (O)$; $AE$ là trục đẳng phương của các đường tròn $(O), (APK)$; $PY$ là trục đẳng phương của các đường tròn $(APK), (NPYZ)$. Suy ra $NZ, AE, PY$ đồng quy. Điều đó có nghĩa là $NZ$ đi qua $M = AE \cap PY$. Nói cách khác, đường thẳng $MN$ luôn đi qua điểm $Z$ cố định.

**Cách 2.** *(Theo bạn Lê Văn Tuấn, 11T, THPT chuyên Lam Sơn, Thanh Hóa).*

Gọi $Q$ là giao điểm thứ hai của $PE$ và $(O)$; $Z$ là giao điểm thứ hai của $MN$ và $(O)$; $L$ là giao điểm của $AA'$ và $QZ$ (h.2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/409/figures/10-t12-405-h2.svg' | relative_url }}" alt="Hình 2 — Lời giải Cách 2 Bài T12/405">
  <figcaption>Hình 2</figcaption>
</figure>

Ta có $(d, AC) \equiv (PK, AK) \pmod{\pi}$ (vì $d \parallel PK$; $AC$ trùng $AK$) $\equiv (PE, AE) \pmod{\pi}$ (vì $P, K, A$ cùng thuộc một đường tròn) $\equiv (QE, AE) \pmod{\pi}$ (vì $PE$ trùng $QE$) $\equiv (QC, AC) \pmod{\pi}$ (vì $Q, E, A, C$ cùng thuộc một đường tròn).

Điều đó có nghĩa là $QC \parallel d$. Từ đó, do $C, d$ cố định, suy ra điểm $Q$ cố định $(1)$.

Áp dụng định lí Pascal cho sáu điểm $A, N, Q, Z, E, A'$, chú ý rằng $AE \cap NZ = M$; $AA' \cap QZ = L$; $NA' \cap QE = P$, suy ra $M, L, P$ thẳng hàng. Mặt khác $MP$ trùng $BC$, $L$ thuộc $BC$, suy ra $L = AA' \cap BC$. Điều đó có nghĩa là điểm $L$ cố định $(2)$. Từ $(1)$ và $(2)$ suy ra điểm $Z$ cố định. Vậy đường thẳng $MN$ luôn đi qua điểm $Z$ cố định. $\square$

**Nhận xét.** Tuyên dương các bạn có lời giải: Phạm Hoàng Giang (Thái Bình), Trịnh Văn Tam (Thanh Hóa), Nguyễn Hiền Trang, Hồ Diên Phúc (Nghệ An), Dương Quốc Khánh (Đồng Nai), Nguyễn Phước Toàn (Quảng Nam), Lê Thị Minh Thảo (Bến Tre), Trương Giang Khang (Bắc Ninh). — *Nguyễn Minh Hà*

---

### Bài L1/405
*Một dây dẫn uốn cong theo đường parabol $y = \alpha x^2$ ($\alpha$ là hằng số dương), được đặt trong từ trường đều, cảm ứng từ $B$ vuông góc với mặt phẳng $xOy$ và hướng vào trong (hình vẽ). Tại thời điểm $t = 0\,(\text{s})$, một thanh dẫn $MN$ bắt đầu chuyển động tịnh tiến theo phương $Oy$ từ gốc $O$ với gia tốc không đổi $a$.*
*a) Tính từ thông qua diện tích mạch $MON$ tại thời điểm $t$.*
*b) Suất điện động cảm ứng trong mạch theo tọa độ $y$ và chiều của dòng điện cảm ứng trên cạnh $MN$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/409/figures/10-l1-405.svg' | relative_url }}" alt="Hình vẽ Bài L1/405 — Thanh dẫn MN trượt trên dây parabol">
  <figcaption>Hình vẽ Bài L1/405</figcaption>
</figure>

**Lời giải.** a) Tại thời điểm $t$, tung độ của thanh dẫn $MN$ bằng $y = \dfrac{at^2}{2}$ còn hoành độ của hai điểm $M$ và $N$ được xác định từ phương trình parabol:

$$y = \alpha x^2 = \frac{at^2}{2} \Rightarrow x_M = -\sqrt{\frac{a}{2\alpha}}\,t; \quad x_N = \sqrt{\frac{a}{2\alpha}}\,t.$$

Diện tích giới hạn bởi thanh $MN$ và dây dẫn ở thời điểm $t$ bằng

$$S = \int_{x_M}^{x_N} \left(\frac{at^2}{2} - \alpha x^2\right)\mathrm{d}x = \frac{a}{3}\sqrt{\frac{2a}{\alpha}}\,t^3.$$

Chọn vectơ pháp tuyến hướng vào trong mặt phẳng hình vẽ thì từ thông qua diện tích của mạch $MON$ ở thời điểm $t$ bằng

$$\phi = B \cdot S = \frac{Ba}{3}\sqrt{\frac{2a}{\alpha}}\,t^3.$$

b) Suất điện động cảm ứng trong mạch ở thời điểm $t$:

$$E_{cu} = \left|-\frac{\mathrm{d}\phi}{\mathrm{d}t}\right| = Ba\sqrt{\frac{2a}{\alpha}}\,t^2 = Ba\sqrt{\frac{2a}{\alpha}}\cdot\frac{2y}{a} = 2B\sqrt{\frac{2a}{\alpha}}\,y.$$

Theo quy tắc Lenxơ dòng điện cảm ứng chạy từ $N$ tới $M$ để tạo ra từ trường làm giảm sự tăng từ thông qua mạch. $\square$

**Nhận xét.** Tuyên dương các bạn có lời giải đúng từ Bắc Ninh, Nam Định, Thanh Hóa, Nghệ An. — *Nguyễn Xuân Quang*

---

### Bài L2/405
*Một vật chuyển động với gia tốc không đổi có độ lớn $a = 5\,\text{m/s}^2$. Tại thời điểm $t_1 = 2\,\text{s}$ vectơ vận tốc và vectơ gia tốc của vật hợp với nhau một góc $\alpha = 60^\circ$ và vận tốc có độ lớn $v_1 = 10\,\text{m/s}$. Hãy xác định:*
*a) Thời điểm mà vận tốc của vật có độ lớn nhỏ nhất. Tính độ lớn nhỏ nhất đó của vận tốc.*
*b) Khoảng cách giữa hai vị trí của vật ở thời điểm $t_1$ và thời điểm ban đầu $t = 0\,\text{s}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/409/figures/10-l2-405.svg' | relative_url }}" alt="Hình vẽ Bài L2/405 — Hệ trục tọa độ Oxy">
  <figcaption>Hình vẽ Bài L2/405</figcaption>
</figure>

**Lời giải.** Chọn hệ trục tọa độ $Oxy$ như hình vẽ. Gốc tọa độ $O$ ở vị trí của vật ở thời điểm $t_1$; gốc thời gian là lúc vật bắt đầu chuyển động; trục $Oy$ theo hướng của vectơ gia tốc.

- Hình chiếu của vectơ gia tốc trên các trục tọa độ là $a_x = 0$; $a_y = a$. Từ đó suy ra phương trình vận tốc của vật trên các trục tọa độ:

$$v_x = v_{1x} = v_1\sin\alpha = 5\sqrt{3}, \qquad v_y = v_{1y} + a(t - t_1) = v_1\cos\alpha + a(t - t_1) = 5t - 5.$$

- Phương trình chuyển động của vật trên các trục tọa độ có dạng:

$$x = x_1 + v_{1x}(t - t_1) = 5\sqrt{3}(t - 2), \qquad y = y_1 + v_{1y}(t - t_1) + \frac{1}{2}a(t - t_1)^2 = 2{,}5t^2 - 5t.$$

a) Độ lớn của vận tốc tại thời điểm $t$ bằng $v = \sqrt{v_x^2 + v_y^2} = \sqrt{25t^2 - 50t + 100} = \sqrt{25(t - 1)^2 + 75}$. Từ đây suy ra khi $t = 1\,(\text{s})$ thì $v = v_{\min} = 5\sqrt{3}\,(\text{m/s})$.

b) Khoảng cách giữa hai vị trí của vật ở thời điểm $t_1$ và thời điểm ban đầu $t = 0$ là $l = \sqrt{(x_1 - x_0)^2 + (y_1 - y_0)^2} = 10\sqrt{3}\,(\text{m})$. $\square$

**Nhận xét.** Tuyên dương các bạn có lời giải tốt từ Nam Định, Hà Nam, Thanh Hóa, Nghệ An, TP. Hồ Chí Minh. — *Nguyễn Văn Thuận*
