---
layout: thtt_article
title: "Cuộc thi giải toán Kỉ niệm 45 năm tạp chí Toán học và Tuổi trẻ (T5/THCS, T6/THCS, T5/THPT, T6/THPT)"
slug: "10-cuoc-thi-giai-toan-ki-niem-45-nam-thtt"
section: "Cuộc thi Kỉ niệm 45 năm THTT"
author: "Ban Giám khảo Cuộc thi Kỉ niệm 45 năm THTT"
issue: 387
month: "09"
year: 2009
magazine_pages: "24–26"
pages: "24–26"
lang: vi
permalink: /thtt/387/10-cuoc-thi-giai-toan-ki-niem-45-nam-thtt/
---

### ★ Bài T5/THCS

*Cho $a, b, c$ là độ dài ba cạnh của một tam giác thỏa mãn $a + b + c = 1$. Chứng minh rằng*

$$1 < \frac{b}{\sqrt{a + b^2}} + \frac{c}{\sqrt{b + c^2}} + \frac{a}{\sqrt{c + a^2}} < 2.$$

**Lời giải.** Do $a, b, c$ là độ dài ba cạnh của một tam giác nên $a, b, c > 0$ và $a + b > c$, $b + c > a$, $c + a > b$. Suy ra $0 < a, b, c < \dfrac{1}{2}$ (do $a + b + c = 1$). Bởi vậy $a + b^2 < a + b < a + b + c = 1$. Tương tự $b + c^2 < 1, c + a^2 < 1$. Do đó

$$\frac{b}{\sqrt{a + b^2}} + \frac{c}{\sqrt{b + c^2}} + \frac{a}{\sqrt{c + a^2}} > b + c + a = 1.$$

Tiếp theo ta có nhận xét

$$a + b^2 = (a + b) + \left(b - \frac{1}{2}\right)^2 - \frac{1}{4} > \frac{1}{2} - \frac{1}{4} = \frac{1}{4} \Rightarrow \frac{b}{\sqrt{a + b^2}} < 2b.$$

Tương tự có $\dfrac{c}{\sqrt{b + c^2}} < 2c$, $\dfrac{a}{\sqrt{c + a^2}} < 2a$. Bởi vậy

$$\frac{b}{\sqrt{a + b^2}} + \frac{c}{\sqrt{b + c^2}} + \frac{a}{\sqrt{c + a^2}} < 2(b + c + a) = 2.$$

Các bất đẳng thức đã được chứng minh. $\square$

*Nhận xét (Nguyễn Minh Đức):* Các bạn học sinh THCS có lời giải tốt đến từ Bắc Ninh, Vĩnh Phúc, Nghệ An, Bình Định.

---

### ★ Bài T6/THCS

*Cho đường tròn $(O)$ đường kính $AB = 2R$. Điểm $C$ thuộc đường tròn ($C$ khác $A$ và $B$). Trên nửa mặt phẳng bờ $AB$ có chứa điểm $C$ kẻ tia $Ay$ tiếp xúc với $(O)$. Gọi $M$ là điểm chính giữa cung nhỏ $AC$. Tia $BC$ cắt $Ay$ tại $Q$, tia $AM$ cắt $BC$ tại $N$. Hãy xác định vị trí của điểm $C$ để đường tròn ngoại tiếp tam giác $MNQ$ tiếp xúc với đường tròn $(O)$.*

**Lời giải.** Từ giả thiết đề ra ta thấy $AM = MC$. Do tam giác $ACN$ vuông tại $C$ nên $M$ là trung điểm của đoạn $AN$. Giả sử đường tròn $(O)$ tiếp xúc với đường tròn ngoại tiếp tam giác $MNQ$ tại $M$. Qua $M$ kẻ tiếp tuyến chung với hai đường tròn nói trên cắt $BQ$ tại $H$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/10-hinh-t6-thcs.svg' | relative_url }}" alt="Hình minh họa Bài T6/THCS — Đường tròn ngoại tiếp tam giác MNQ tiếp xúc với (O)">
  <figcaption>Hình minh họa Bài T6/THCS</figcaption>
</figure>

Lúc đó do $OM \parallel BQ$, $OM \perp MH$, suy ra $BQ \perp MH$. Trong tam giác cân $MNC$, đường $MH$ là đường cao nên nó cũng là đường phân giác, nghĩa là $\widehat{NMH} = \widehat{CMH}$. $(1)$ Lại có $\widehat{MQN} = \widehat{NMH}$, $(2)$ và $\widehat{MBC} = \widehat{CMH}$. $(3)$ Từ $(1), (2)$ và $(3)$ suy ra $\widehat{MQN} = \widehat{MBC}$, dẫn đến tam giác $MQB$ cân tại $M$. Kết hợp với tam giác $MNC$ cân tại $M$, tam giác $BAN$ cân tại $B$ ta thu được $QC = BN = AB$.

Từ đây, sử dụng hệ thức lượng cho tam giác vuông $QAB$, ta có

$$AB^2 = BC \cdot BQ = BC(BC + QC) = BC^2 + BC \cdot AB,$$

hay $BC^2 + AB \cdot BC - AB^2 = 0$. Do đó

$$BC = \left(\frac{\sqrt{5} - 1}{2}\right)AB = R(\sqrt{5} - 1).$$

Vậy điểm $C$ nằm trên đường tròn $(O)$ và cách điểm $B$ một khoảng $R(\sqrt{5} - 1)$ thì đường tròn ngoại tiếp tam giác $MNQ$ tiếp xúc với đường tròn $(O)$. $\square$

*Nhận xét (Hồ Quang Vinh):* Số lời giải gửi về Tòa soạn không nhiều. Các bạn có lời giải tốt hơn cả đến từ Bắc Ninh, Thái Bình, Nghệ An, Bình Định, Bạc Liêu, TP. Hồ Chí Minh.

---

### ★ Bài T5/THPT

1) *Chứng minh rằng với mỗi số nguyên dương $a$ luôn tồn tại vô số số nguyên dương lẻ $n$ để $a^n + 2009^n$ không chia hết cho $n$.*
2) *Tìm tất cả các số nguyên dương $a$ thỏa mãn điều kiện: Có vô số số nguyên dương lẻ $n$ để $a^n + 2009^n$ chia hết cho $n$.*

**Lời giải.** Để cho gọn đặt $b = 2009$.

1) Chọn số nguyên tố $p > a + b$. Theo định lí Fermat nhỏ $a^p + b^p \equiv a + b \not\equiv 0 \pmod{p}$. Vì có vô số số nguyên tố $p > a + b$ nên suy ra điều phải chứng minh.
2) Ta chứng minh $a$ có tính chất đã nêu khi và chỉ khi $a \neq 2^k - 2009 = 2^k - b$.
   - Giả sử $a + b \neq 2^k$. Gọi $m$ là một ước lẻ của $a + b$ ($m > 1$). Đặt $x_k = m^k$. Ta chứng minh $a^{x_k} + b^{x_k} \;\vdots\; x_k$ bằng quy nạp. Với $k = 1$, $a^{x_1} + b^{x_1} = a^m + b^m \;\vdots\; (a + b) \;\vdots\; m = x_1$. Giả sử $a^{x_k} + b^{x_k} \;\vdots\; x_k$. Khi đó

$$a^{x_{k+1}} + b^{x_{k+1}} = a^{x_k m} + b^{x_k m} = (A + B)\sum_{i=0}^{m-1} A^{m-1-i} B^i (-1)^i,$$

ở đó $A = a^{x_k}$; $B = b^{x_k}$. Theo giả thiết quy nạp $A + B \;\vdots\; m^k \Rightarrow A \equiv -B \pmod{m} \Rightarrow \sum_{i=0}^{m-1} A^{m-1-i}(-B)^i \equiv m A^{m-1} \equiv 0 \pmod{m}$. Do đó $a^{x_{k+1}} + b^{x_{k+1}} \;\vdots\; m^{k+1} = x_{k+1}$.

   - Đảo lại, giả sử $a + b = 2^k$. Ta sẽ chứng minh khi đó $\forall n$ lẻ, $n > 1$ thì $a^n + b^n \;\not\vdots\; n$. Giả sử trái lại tồn tại $n > 1$, $n$ lẻ để $a^n + b^n \;\vdots\; n$. Gọi $p$ là ước nguyên tố bé nhất của $n$. Khi đó $a^n \equiv -b^n \pmod{p}$. Ta có $a \;\not\vdots\; p$ và $b \;\not\vdots\; p$ (vì nếu trái lại suy ra $p \mid a + b = 2^k$, vô lí do $p$ lẻ). Do $n$ lẻ nên $a^n \equiv -b^n \equiv (-b)^n \pmod{p}$. $(1)$ Đặt $A = \{k \in \mathbb{N}^* : a^k \equiv (-b)^k \pmod{p}\}$ và $h = \min A$.
   - *Nhận xét:* Với mỗi $k \in A$ thì $k \;\vdots\; h$. Thật vậy, giả sử $k = qh + r$, $0 \le r < h$. Vì $a^k \equiv (-b)^k \pmod{p}$ và $a^{qh} \equiv (-b)^{qh} \pmod{p}$ nên $a^r \equiv (-b)^r \pmod{p}$. Nếu $r \ge 1$ thì $r \in A$, $r < h$, trái với cách chọn $h$. Thành thử $r = 0$.
   - Theo $(1)$, $n \in A$. Mặt khác $a^{p-1} \equiv (-b)^{p-1} \equiv 1 \pmod{p}$ nên $p - 1 \in A$. Theo nhận xét $h \mid n$ và $h \mid p - 1$. Nếu $h > 1$ thì $h$ có ước nguyên tố $q$; suy ra $q \mid n$ và $q \mid p - 1 \Rightarrow q \mid n, q < p$, mâu thuẫn vì $p$ là ước nguyên tố bé nhất của $n$. Do đó $h = 1$, tức $a \equiv -b \pmod{p} \Rightarrow p \mid a + b = 2^k$, vô lí. $\square$

*Nhận xét (Đặng Hùng Thắng):* Chỉ có 6 bạn giải đúng bài này (tuy cách giải chưa thật ngắn gọn): Trần Thế Khải, Mai Anh Bằng (Hà Nội), Lê Tuấn Tú (Vĩnh Phúc), Lê Văn Huỳnh (Hải Dương), Nguyễn Vương Khôi (Thanh Hóa), Đặng Cảnh Thiện (Nghệ An).

---

### ★ Bài T6/THPT

*Cho tam giác $ABC$ với $BC$ là cạnh nhỏ nhất. Trên $AB, AC$ thứ tự lấy các điểm $M, N$ sao cho $BM = BC$ và $CN = CB$. Chứng minh rằng*

$$\frac{MN}{BC} = \sqrt{3 - 2(\cos A + \cos B + \cos C)}.$$

**Lời giải.** *(Theo các bạn Đào Trọng Anh, 11A4, THPT Nguyễn Gia Thiều, Long Biên, Hà Nội và Nguyễn Thị Ngọc An, 11A1, Khối THPT chuyên, ĐH Vinh, Nghệ An).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/387/figures/10-hinh-t6-thpt.svg' | relative_url }}" alt="Hình minh họa Bài T6/THPT — Tam giác ABC với BM = BC = CN">
  <figcaption>Hình minh họa Bài T6/THPT</figcaption>
</figure>

Từ giả thiết $BM = BC = CN$, chú ý rằng $\cos(\overrightarrow{MB}, \overrightarrow{BC}) = -\cos B$, $\cos(\overrightarrow{MB}, \overrightarrow{CN}) = -\cos A$, $\cos(\overrightarrow{BC}, \overrightarrow{CN}) = -\cos C$, ta có

$$MN^2 = (\overrightarrow{MB} + \overrightarrow{BC} + \overrightarrow{CN})^2$$

$$= MB^2 + BC^2 + CN^2 + 2MB \cdot BC \cos(\overrightarrow{MB}, \overrightarrow{BC}) + 2MB \cdot CN \cos(\overrightarrow{MB}, \overrightarrow{CN}) + 2BC \cdot CN \cos(\overrightarrow{BC}, \overrightarrow{CN})$$

$$= BC^2\big(3 - 2(\cos A + \cos B + \cos C)\big).$$

Suy ra $\dfrac{MN}{BC} = \sqrt{3 - 2(\cos A + \cos B + \cos C)}$. $\square$

*Nhận xét (Nguyễn Minh Hà):* 1) Rất nhiều bạn tham gia giải và đều cho lời giải đúng, tuy nhiên nhiều bạn giải quá dài. 2) Một vài bạn nhận xét đúng rằng nên thay giả thiết "$BC$ là cạnh nhỏ nhất" bằng giả thiết "$M, N$ thứ tự thuộc các tia $BA, CA$". 3) Từ kết quả trên, chú ý tới đẳng thức quen thuộc $\cos A + \cos B + \cos C = 1 + \dfrac{r}{R}$, ta có $\dfrac{MN}{BC} = \sqrt{1 - 2\dfrac{r}{R}}$. 4) Nhiều bạn có lời giải tốt đến từ Hà Nội, Hải Dương, Hà Tĩnh, Thừa Thiên – Huế, Đăk Lăk, TP. Hồ Chí Minh, Quảng Ngãi, Bình Định, Đồng Nai, Bến Tre.
