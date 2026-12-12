---
layout: thtt_article
title: "Các phương thức định hướng có căn cứ nhằm tìm tòi lời giải các bài toán ở trường phổ thông"
slug: 10-cac-phuong-thuc-dinh-huong-co-can-cu-nham-tim-toi-loi-giai-cac-bai-toan-o-truong-pho-thong
section: "Diễn đàn dạy học Toán"
author: "Đào Tam (GV Khoa Toán, Đại học Vinh)"
issue: 465
month: "03"
year: 2016
magazine_pages: "28–30"
pages: [30, 31, 32]
lang: vi
permalink: /thtt/465/10-cac-phuong-thuc-dinh-huong-co-can-cu-nham-tim-toi-loi-giai-cac-bai-toan-o-truong-pho-thong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/465/photos/header-dien-dan-day-hoc-toan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học Toán">
</figure>

*Khi tìm tòi để phát hiện hướng giải một bài toán không mẫu mực người ta quan tâm tìm câu trả lời cho các câu hỏi then chốt sau:*
- *Căn cứ vào đâu để định hướng đúng đắn đường lối giải một bài toán?*
- *Những loại hình tri thức nào đã biết là chủ yếu trong việc điều chỉnh các hoạt động tìm tòi lời giải?*
- *Hoạt động ngôn ngữ tham gia vào việc tìm tòi lời giải một bài toán như thế nào?*

*Bài viết này đề cập tới một số phương thức định hướng đúng cách huy động kiến thức để giải một bài toán và từ đó làm sáng tỏ kỹ thuật thực hiện lời giải.*

---

## Phương thức 1. Tạo nhiều cơ hội để học sinh nhận thức vai trò của mối liên hệ nhân quả trong hoạt động tìm kiếm lời giải

Ý nghĩa triết học sâu xa này thể hiện trong hoạt động giải toán ở chỗ: Sáng tỏ điều cần tìm, cần chứng minh trong bài toán có nguồn gốc từ tri thức nào đã biết. Chẳng hạn, nếu điều cần tìm liên quan tới độ dài đoạn thẳng, tích các độ dài, bình phương độ dài, độ lớn góc thì ta thường dùng tích vô hướng hay định lý dẫn xuất từ tích vô hướng là: định lý côsin và định lý sin trong tam giác. Thật vậy, tích các độ dài $a; b$ chính là tích vô hướng của hai vectơ $\vec{u}; \vec{v}$ cùng hướng và $|\vec{u}| = a; |\vec{v}| = b$. Khi đó $\vec{u} \cdot \vec{v} = |\vec{u}| \cdot |\vec{v}| \cos 0^\circ = a \cdot b$.

Đặc biệt $\vec{u}^2 = \vec{u} \cdot \vec{u} = a^2$; $\cos\alpha = \vec{i} \cdot \vec{j}$; trong đó $\vec{i}; \vec{j}$ là các vectơ đơn vị và góc giữa chúng bằng $\alpha$. Có thể lập luận khi gặp dạng toán liên quan tới độ dài, tích các độ dài, bình phương độ dài và độ lớn góc thì người ta sử dụng hình học đồng dạng. Điều này có thể giải thích là từ hình học đồng dạng và dời hình là trường hợp riêng của nó, có thể chứng minh định lý Pythagore. Từ định lý này có thể chứng minh định lý côsin trong tam giác. Từ định lý côsin có thể suy ra định lý sin trong tam giác và từ đó xây dựng được các kiến thức về hệ thức lượng.

### Thí dụ 1.1
Xét $\triangle ABC$ có góc $\widehat{BAC} = \alpha$ thay đổi ($0^\circ < \alpha < 180^\circ$), các cạnh $AB = 2$; $AC = 5$. $D$ là điểm thuộc nửa mặt phẳng có bờ là đường thẳng $BC$ không chứa đỉnh $A$ sao cho $\triangle BCD$ đều. Hãy xác định $\alpha$ để độ dài đoạn $AD$ lớn nhất.

Có thể định hướng theo hai cách giải bài toán trên như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/465/figures/dd-day-hoc-h1.svg' | relative_url }}" alt="Hình 1 — Thí dụ 1.1">
  <figcaption>Hình 1</figcaption>
</figure>

**Cách 1.** Biểu thị $AD$ qua biểu thức phụ thuộc $\alpha$: $AD = f(\alpha)$. Bài toán xác định độ dài $AD$ nên theo nhận xét trên ta sẽ sử dụng định lý côsin cho các tam giác thích hợp (h.1). Áp dụng định lý côsin cho $\triangle ABC$ ta có $BC^2 = 29 - 20\cos\alpha$ $(1)$. Đặt $\widehat{ABC} = \beta$. Khi đó nhờ định lý côsin áp dụng cho $\triangle ABC$ ta có $\cos\beta = \dfrac{2 - 5\cos\alpha}{\sqrt{29 - 20\cos\alpha}}$. Áp dụng định lý côsin cho $\triangle ABD$ ta có:

$$AD^2 = 33 - 20\cos\alpha - 4\sqrt{29 - 20\cos\alpha}\times(\cos 60^\circ \cos\beta - \sin 60^\circ \sin\beta) \quad (2).$$

Thay $\sin\beta = \sqrt{1 - \dfrac{(2 - 5\cos\alpha)^2}{29 - 20\cos\alpha}} = \dfrac{5\sin\alpha}{\sqrt{29 - 20\cos\alpha}}$ vào $(2)$ ta nhận được $AD^2 = 29 - 20\cos(60^\circ + \alpha)$.

$AD$ lớn nhất $\Leftrightarrow AD^2$ lớn nhất. Điều đó xảy ra khi và chỉ khi $20\cos(60^\circ + \alpha)$ bé nhất, khi đó $\alpha = 120^\circ$ và giá trị lớn nhất của $AD = 7$.

**Cách 2.** *Nhận xét.* Bài toán liên quan đến độ dài nên ta sử dụng phép dời hình (h.1). Thực hiện phép quay $Q$ có tâm $C$, góc quay bằng $60^\circ$ (cùng chiều kim đồng hồ). Khi đó qua phép quay $Q_C^{60^\circ}$ ảnh của $D$ là $B$; ảnh của $A$ là $A_1$. Từ đó ảnh của đoạn $AD$ là $A_1B$ và $AD = A_1B$. Sử dụng BĐT tam giác ta có $AD = A_1B \le AB + AA_1$; đẳng thức xảy ra $\Leftrightarrow A \in BA_1$. Khi đó do $\widehat{CAA_1} = 60^\circ$ nên $\widehat{BAC} = 120^\circ$ và $BA_1$ lớn nhất khi và chỉ khi $AD$ lớn nhất. Từ đó $AD$ nhận giá trị lớn nhất bằng $7$. $\square$

### Thí dụ 1.2
Cho tam giác $ABC$ với $AB \ne AC$. Các điểm $M, N$ di động trên các tia $BA, CA$ sao cho $BM = CN$. Chứng minh rằng đường trung trực của đoạn thẳng $MN$ luôn đi qua một điểm cố định.

**Cách giải.** (h.2)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/465/figures/dd-day-hoc-h2.svg' | relative_url }}" alt="Hình 2 — Thí dụ 1.2">
  <figcaption>Hình 2</figcaption>
</figure>

Điều kiện của bài toán liên quan tới độ dài các đoạn thẳng $BM$ và $CN$ ($BM = CN$) và chúng thuộc hai đường thẳng khác phương nên có một phép quay biến $B$ thành $C$ và $M$ thành $N$.

Từ đó điểm cố định được dự đoán là tâm của phép quay nói trên. Phép quay biến $B$ thành $C$ và $M$ thành $N$ nên tâm của phép quay đó là giao của các trung trực của đoạn $BC$ và đoạn $NM$. Giả sử $S$ là giao của hai đường trung trực nói trên, khi đó $\triangle SBM = \triangle SCN$ (c.c.c). Từ đó $\widehat{SBM} = \widehat{SCN}$. Khi đó $\widehat{SBA} = \widehat{SCA}$, suy ra $S$ thuộc đường tròn $(\mathscr{C})$ ngoại tiếp $\triangle ABC$. Vậy $S$ là giao của $(\mathscr{C})$ và trung trực của đoạn $BC$ nên $S$ cố định. $\square$

---

## Phương thức 2. Diễn đạt lại giả thiết và kết luận của bài toán về dạng sáng tỏ được cách kết nối với tri thức đã có để phát hiện hướng giải

Có thể làm sáng tỏ các phương thức này qua thí dụ sau đây:

### Thí dụ 2.1
Cho $2k + 1$ số tự nhiên đôi một khác nhau ($k \ge 1; k \in \mathbb{N}^*$) thỏa mãn tổng của $k + 1$ số tự nhiên bất kỳ trong các số đã cho lớn hơn tổng của $k$ số còn lại cộng với $2016$. Chứng minh rằng mỗi số tự nhiên trong $2k + 1$ đã cho lớn hơn $k + 2016$.

**Cách giải.** Rõ ràng với mỗi $k \ge 1$ có vô số bộ $2k + 1$ số thỏa mãn điều kiện đã cho. Từ đó học sinh (HS) gặp khó khăn khi tìm lời giải cho mọi bộ $2k + 1$ thỏa mãn điều kiện bài toán.

Do mỗi bộ $2k + 1$ số tự nhiên hữu hạn nên có thể sắp xếp chúng theo thứ tự tăng dần:

$$a_1 < a_2 < a_3 < \dots < a_{2k} < a_{2k+1} \quad (1).$$

Từ đó có thể diễn đạt lại bài toán như sau: *Cho $2k + 1$ số tự nhiên thỏa mãn điều kiện $(1)$ và tổng của $k + 1$ số bất kỳ lấy trong $(1)$ lớn hơn tổng của $k$ số còn lại cộng với $2016$. Chứng minh rằng mỗi số trong các số lấy từ $(1)$ lớn hơn $k + 2016$.*

Với cách diễn đạt trên sẽ xuất hiện ý tưởng chứng minh là chỉ ra $a_1 > k + 2016$. Nói cách khác, phải chứng tỏ số bé nhất lớn hơn $k + 2016$. Khi đó ta có kỹ thuật chứng minh như sau:

$$a_{k+2} + a_{k+3} + \dots + a_{2k+1} + 2016 < a_1 + a_2 + \dots + a_{k+1} \Leftrightarrow (a_{k+2} - a_2) + (a_{k+3} - a_3) + \dots + (a_{2k+1} - a_{k+1}) + 2016 < a_1.$$

Do mỗi số hạng trong dấu ngoặc ở vế trái lớn hơn hoặc bằng $1$ (hiệu hai số tự nhiên khác nhau) do có $k$ số hạng trong ngoặc nên $a_1 > k + 2016$. $\square$

### Thí dụ 2.2
Tìm các số nguyên dương $a, b, c, d$ thỏa mãn

$$a^2 + b^2 + c^2 + d^2 + 12 < ab + 3b + 6c + 2d \quad (1).$$

**Cách giải.** Vì các số cần tìm nguyên, dương nên vế trái và vế phải của BĐT $(1)$ là những số nguyên, dương, sai khác nhau ít nhất một đơn vị. Khi đó có thể diễn đạt lại bài toán: *Tìm các số nguyên, dương $a, b, c, d$ thỏa mãn:*

$$a^2 + b^2 + c^2 + d^2 + 13 \le ab + 3b + 6c + 2d \quad (2).$$

Khi đó $(2) \Leftrightarrow a^2 + b^2 + c^2 + d^2 + 13 - ab - 3b - 6c - 2d \le 0$ $(3)$.

Vế trái của BĐT $(3)$ gợi cho HS liên tưởng đưa về dạng tổng các bình phương đúng:

$$(3) \Leftrightarrow \left(a - \frac{1}{2}b\right)^2 + 3\left(\frac{1}{2}b - 1\right)^2 + (c - 3)^2 + (d - 1)^2 \le 0 \Leftrightarrow a = 1; b = 2; c = 3; d = 1. \quad \square$$

---

## Phương thức 3. Diễn đạt cái đã cho, điều cần tìm, cần chứng minh theo các ngôn ngữ khác nhau và lựa chọn ngôn ngữ thuận tiện cho việc kết nối với tri thức đã có

### Thí dụ 3.1
Tìm giá trị nhỏ nhất của biểu thức $\sqrt{1 + x^2 - x} + \sqrt{1 + x^2 - \sqrt{3}x}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/465/figures/dd-day-hoc-h3.svg' | relative_url }}" alt="Hình 3 — Thí dụ 3.1">
  <figcaption>Hình 3</figcaption>
</figure>

Qua trải nghiệm của HS giải bài toán trên cho thấy họ gặp khó khăn khi sử dụng đạo hàm để giải quyết bài toán. Có thể hướng dẫn HS nhận xét các biểu thức trong căn dương. Với hai giá trị của $x$ đối nhau thì với $x$ âm giá trị của biểu thức lớn hơn khi $x$ dương.

Vậy giá trị nhỏ nhất của biểu thức chỉ đạt với $x$ dương. Từ đó có thể hướng dẫn HS liên tưởng $\sqrt{1 + x^2 - x}$ là độ dài cạnh $BD$ của tam giác $ABD$ có $AB = 1; AD = x$. Có thể kiểm tra điều đó nhờ sử dụng định lý côsin cho $\triangle ABD$ có $\widehat{BAD} = 60^\circ$ (h.3). Tương tự $\sqrt{1 + x^2 - \sqrt{3}x}$ là độ dài cạnh $CD$ của $\triangle ACD$ có $AC = 1; AD = x$ và $\widehat{CAD} = 30^\circ$. Từ đó nhờ BĐT tam giác ta có $BD + DC \ge BC$, đẳng thức xảy ra khi và chỉ khi $D \in BC$. Khi đó $BD + DC = BC = \sqrt{2}$. Từ đó giá trị nhỏ nhất của biểu thức nói trên bằng $\sqrt{2}$.

### Thí dụ 3.2
Cho tam giác đều $ABC$, trên cạnh $BC$ lấy các điểm $A_1, A_2$ sao cho $BA_1 = A_1A_2 = A_2C$. Trên cạnh $CA$ lấy các điểm $B_1, B_2$ sao cho $CB_1 = B_1B_2 = B_2A$. Trên $AB$ lấy các điểm $C_1, C_2$ sao cho $AC_1 = C_1C_2 = C_2B$. Chứng minh rằng các giao điểm của các cặp đường thẳng: $(BB_2; CC_1)$, $(AA_1; BB_2)$, $(AA_1; CC_2)$, $(CC_2; BB_1)$, $(BB_1; AA_2)$, $(AA_2; CC_1)$, là các đỉnh của một lục giác có các đường chéo đồng quy.

Gọi $M, N, P, Q, R, S$ theo thứ tự là giao điểm của các cặp đường thẳng nêu trên. Khi giải bài này nhiều HS ngộ nhận lục giác $MNPQRS$ là lục giác đều và chứng tỏ các đường chéo đồng quy, việc ngộ nhận như vậy là sai vì các cặp cạnh đối của lục giác này thuộc hai đường thẳng cắt nhau.

Sau đây là cách giải được diễn đạt theo ngôn ngữ gần gũi với HS.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/465/figures/dd-day-hoc-h4.svg' | relative_url }}" alt="Hình 4 — Thí dụ 3.2">
  <figcaption>Hình 4</figcaption>
</figure>

Do tam giác đều có ba đường cao là ba trục đối xứng của tam giác đó. Xét đường cao $AA_0$ qua phép đối xứng trục $AA_0$ ảnh của $A$ là chính nó; ảnh của $B$ là $C$; ảnh của $C$ là $B$. Khi đó do phép đối xứng bảo tồn góc và độ dài đoạn thẳng nên ảnh của $C_2$ là $B_1$; ảnh của $B_1$ là $C_2$; ảnh của $B_2$ là $C_1$; ảnh của $C_1$ là $B_2$. Từ đó suy ra các điểm $M$ và $Q$ qua phép đối xứng trục $AA_0$ có ảnh là chính nó (h.4). Lập luận tương tự $P$ và $S$ là hai điểm thuộc trục đối xứng $BB_0$; $N$ và $R$ thuộc trục đối xứng $CC_0$. Từ đó do các đường cao đồng quy nên suy ra các đường chéo của lục giác $MNPQRS$ đồng quy tại trực tâm $H$ của tam giác $ABC$.

Trên đây chúng tôi trình bày ba phương thức giúp định hướng tìm tòi lời giải các bài toán, bạn đọc có thể nghiên cứu đề xuất thêm các phương thức khác giúp cho việc định hướng tìm tòi lời giải các bài toán ở trường phổ thông thêm phong phú hơn.
