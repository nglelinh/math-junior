---
layout: thtt_article
title: "Giới thiệu vắn tắt Lý thuyết tập hợp ngây thơ của Cantor"
slug: "05-gioi-thieu-van-tat-ly-thuyet-tap-hop-ngay-tho-cua-cantor"
section: "Lịch sử Toán học"
author: "Nguyễn Thủy Thanh (Trường ĐHKHTN, ĐHQG Hà Nội)"
issue: 547
month: 1
year: 2023
magazine_pages: "16–21"
lang: vi
permalink: /thtt/547/05-gioi-thieu-van-tat-ly-thuyet-tap-hop-ngay-tho-cua-cantor/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/photos/sec-lich-su.webp' | relative_url }}" alt="Chuyên mục Lịch sử Toán học">
</figure>

Lý thuyết tập hợp (LTTH) do nhà toán học Georg Cantor sáng lập vào thế kỷ XIX, được Bertrand Russell đánh giá là một trong những nhà tư tưởng vĩ đại nhất của thời đại, và nhóm Nikolas Bourbaki ghi nhận là nền tảng lôgic chung mà toàn bộ toán học hiện đại có thể xây dựng từ đó[^1]. Phần trình bày tóm lược dưới đây đề cập đến dạng sơ khai của lý thuyết này, thường gọi là *Lý thuyết tập hợp ngây thơ*[^2].

### $1^\circ$. Việc định nghĩa khái niệm tập hợp

Khái niệm "tập hợp" đóng vai trò là khái niệm nguyên thủy trong toán học nên không thể định nghĩa chặt chẽ bằng những khái niệm đơn giản hơn. Thật vậy, nếu mỗi khái niệm đều phải định nghĩa qua một khái niệm đơn giản hơn thì quá trình truy ngược đó phải dừng lại ở những khái niệm gốc chỉ có thể giải thích qua mô tả trực giác và ví dụ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/photos/photo-cantor.webp' | relative_url }}" alt="Chân dung Georg Cantor (1845–1918)">
  <figcaption>Georg Cantor (1845–1918)</figcaption>
</figure>

Trong tác phẩm *Cơ sở của LTTH* (1883), Cantor mô tả tập hợp một cách trực giác như một tổng thể gồm nhiều đối tượng được hình dung như một thể thống nhất. Trong thực hành, từ "tập hợp" thường đồng nghĩa với các cách gọi như *lớp* (lớp các hàm), *hệ thống* (hệ thống số thực), *họ* (họ đường cong), *quần thể* (quần thể di tích), *bầy* (bầy thiên nga), *đàn* (đàn sếu bay qua), ...

### $2^\circ$. Cách xác định tập hợp và các phép toán trên tập hợp

Một tập hợp được tạo thành từ các đối tượng gọi là *phần tử*. Thông thường tập hợp ký hiệu bằng chữ in hoa $A, B, C, \ldots$, còn phần tử ký hiệu bằng chữ thường $a, b, c, \ldots$

- Ký hiệu $a \in A$ đọc là "$a$ thuộc $A$"; $a \notin A$ (hoặc $a \bar{\in} A$) đọc là "$a$ không thuộc $A$".
- Tập hợp không chứa phần tử nào gọi là *tập hợp rỗng*, ký hiệu $\varnothing$ (chẳng hạn tập nghiệm thực của phương trình $x^2 + 1 = 0$).
- Hai cách xác định tập hợp cơ bản: (i) *liệt kê phần tử* trong dấu ngoặc nhọn $\{a, b, c, \ldots\}$; (ii) *chỉ rõ thuộc tính đặc trưng* phân biệt phần tử thuộc tập hợp với các đối tượng khác.

Với hai tập hợp $A$ và $B$, ta xét các quan hệ và phép toán sau:

1. **Quan hệ bằng nhau:** $A = B \iff A \subset B$ và $B \subset A$ (hai tập hợp gồm cùng những phần tử như nhau). Nếu không bằng nhau thì viết $A \ne B$.
2. **Phép hợp (phép cộng):** $C = A \cup B = \{x : x \in A \text{ hoặc } x \in B\}$.
   - *Ví dụ 1.* $A = \{0, 2, 4, 6, \ldots, 2n, \ldots\}$ và $B = \{1, 3, 5, \ldots, 2n + 1, \ldots\}$. Khi đó $A \cup B = \{0, 1, 2, 3, 4, \ldots, n, \ldots\} = \mathbb{N}$.
3. **Phép giao:** $P = A \cap B = \{x : x \in A \text{ và } x \in B\}$. Nếu $A \cap B = \varnothing$ thì $A$ và $B$ rời nhau.
   - *Ví dụ 2.* Trong Ví dụ 1 ta có $A \cap B = \varnothing$.
4. **Phép trừ (hiệu):** $H = A \setminus B = \{x : x \in A \text{ và } x \notin B\}$.
   - *Ví dụ 3.* Trong Ví dụ 1 ta có $\mathbb{N} \setminus \{1, 3, 5, \ldots, 2n + 1, \ldots\} = \{2, 4, 6, \ldots, 2n, \ldots\}$ (và $0$).

Các phép toán trên tập hợp thỏa mãn các luật giao hoán, kết hợp, phân phối quen thuộc của số học, đồng thời có các tính chất đặc thù:
- (i) $A \cup A = A$;\quad $A \cup B = A$ nếu $B \subset A$;
- (ii) $A \cap A = A$;\quad $A \cap B = A$ nếu $A \subset B$.

Nếu mọi phần tử của $A$ đều thuộc $B$ thì $A$ là *tập hợp con* của $B$, ký hiệu $A \subset B$ (hay $B \supset A$). Luôn có $A \subset A$ và $\varnothing \subset A$ với mọi tập hợp $A$ (bằng phản chứng: nếu $\varnothing \not\subset A$ thì $\varnothing$ phải có ít nhất một phần tử không thuộc $A$, vô lý). Nếu $A \subset B$ nhưng $A \ne B$ thì $A$ là *tập hợp con thực sự* (THCTS) của $B$.

### $3^\circ$. Tập hợp tương đương

Một tập hợp $A$ được gọi là *hữu hạn* nếu có thể đếm hết các phần tử của nó và số lượng phần tử biểu thị bằng một số tự nhiên nào đó.
- *Ví dụ 1.* Tập hợp các chữ cái tiếng Việt là hữu hạn.
- *Ví dụ 2.* Trong tác phẩm *Người đếm cát*, Archimedes ước tính số hạt cát lấp đầy vũ trụ là hữu hạn, khoảng $8 \cdot 10^{63}$.

Ngược lại, tập hợp có số phần tử nhiều hơn mọi số lượng hữu hạn định trước gọi là *tập hợp vô hạn* (đơn giản nhất là $\mathbb{N}$). Từ ý tưởng trực giác về ghép cặp một–một giữa khách và ghế trong khán phòng, Cantor định nghĩa *phép tương ứng đơn trị một–một* (gọi tắt là *phép tương ứng một–một*):

**Định nghĩa.**
1. Nếu theo một quy tắc nào đó, mỗi phần tử $a \in A$ tương ứng với một và chỉ một phần tử $b \in B$, và ngược lại mỗi $b \in B$ tương ứng với một và chỉ một $a \in A$, thì giữa $A$ và $B$ có một *phép tương ứng một–một*.
2. Nếu giữa $A$ và $B$ tồn tại một phép tương ứng một–một thì $A$ và $B$ gọi là *tương đương* (cùng lực lượng), ký hiệu $A \sim B$.

Quan hệ tương đương $\sim$ có các tính chất: phản xạ ($A \sim A$), đối xứng ($A \sim B \Rightarrow B \sim A$), và bắc cầu ($A \sim B,\ B \sim C \Rightarrow A \sim C$).

**Ví dụ:**
1. Hai tập hợp hữu hạn tương đương khi và chỉ khi chúng có cùng số phần tử.
2. $\mathbb{N}$ tương đương với tập các số chẵn qua phép tương ứng $f(n) = 2n$ ($n = 0, 1, 2, \ldots$).
3. $\mathbb{N}$ tương đương với tập các số nguyên $\mathbb{Z}$ qua phép tương ứng:
$$y = \left[\frac{x}{2}\right](-1)^x, \quad x \in \mathbb{N},\ y \in \mathbb{Z},$$
trong đó $[\alpha]$ là phần nguyên của $\alpha$.

Nhận thấy tập vô hạn $\mathbb{N}$ tương đương với một tập con thực sự của chính nó — tính chất hoàn toàn không có ở tập hữu hạn — Richard Dedekind đã đưa ra định nghĩa đặc trưng cho tập vô hạn:

**Định nghĩa (R. Dedekind).** *Một tập hợp được gọi là vô hạn nếu nó chứa một tập hợp con thực sự tương đương với nó.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/photos/photo-dedekind.webp' | relative_url }}" alt="Chân dung Richard Dedekind (1831–1916)">
  <figcaption>Richard Dedekind (1831–1916)</figcaption>
</figure>

### $4^\circ$. Lực lượng của tập hợp

**Định nghĩa (G. Cantor).** *Phân chia mọi tập hợp thành các lớp sao cho hai tập hợp ở cùng một lớp khi và chỉ khi chúng tương đương nhau. Gán cho mỗi lớp một ký hiệu $\alpha$, gọi là lực lượng (bản số) của mọi tập hợp thuộc lớp đó, ký hiệu $\operatorname{card} A = \alpha$.*

Chẳng hạn, lớp chứa $A = \{a, b, c\}$ ứng với lực lượng $3$. Nếu các tập $A, B, C, \ldots, E$ thuộc cùng một lớp có bản số $\alpha$ thì $\operatorname{card} A = \operatorname{card} B = \operatorname{card} C = \cdots = \operatorname{card} E = \alpha$. Nếu $A$ và $B$ không tương đương thì lực lượng của chúng khác nhau ($\alpha \ne \beta$).

Với tập hữu hạn, lực lượng chính là số phần tử; với tập vô hạn, lực lượng là sự khái quát tự nhiên của khái niệm số lượng. Cantor chỉ ra có ít nhất hai loại vô hạn khác nhau:
- **Vô hạn đếm được:** Lực lượng của $\mathbb{N}$ và mọi tập tương đương với $\mathbb{N}$, ký hiệu là $\aleph_0$ (alép-zero).
- **Vô hạn không đếm được (lực lượng Continuum):** Lực lượng của tập các điểm trên một đoạn thẳng, ký hiệu là $C$.

### $5^\circ$. So sánh các lực lượng. Các định lý cơ bản về LTTH ngây thơ

**Định nghĩa.** *Giả sử $A$ và $B$ có lực lượng tương ứng là $\alpha$ và $\beta$. Nếu (i) $A$ và $B$ không tương đương, nhưng (ii) $B$ chứa một tập con $B^* \sim A$, thì ta nói $B$ có lực lượng lớn hơn $A$ và viết $\alpha < \beta$ (hay $\beta > \alpha$).*

Chẳng hạn, với $A = \{a_1, \ldots, a_{32}\}$ và $B = \{b_1, \ldots, b_{49}\}$ thì $\operatorname{card} A = 32 < 49 = \operatorname{card} B$ vì $A \sim B^* = \{b_1, \ldots, b_{32}\} \subset B$.

Hai định lý nền tảng của LTTH ngây thơ là:

**Định lý Cantor–Bernstein.** *Nếu mỗi tập hợp trong hai tập hợp cho trước tương đương với một tập hợp con thực sự của tập hợp kia thì chúng tương đương với nhau và có cùng lực lượng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/photos/photo-bernstein.webp' | relative_url }}" alt="Chân dung Felix Bernstein (1878–1956)">
  <figcaption>Felix Bernstein (1878–1956)</figcaption>
</figure>

Sau khi Cantor nêu giả thuyết và trao đổi với Dedekind, sinh viên trẻ của Dedekind là Felix Bernstein[^3] (1878–1956) đã chứng minh trọn vẹn định lý này vào thập niên 1890.

**Định lý Cantor (1878).** *Lực lượng của tập hợp mọi tập hợp con của một tập hợp không rỗng bất kỳ luôn lớn hơn lực lượng của chính tập hợp đó.*

Chẳng hạn, với $S = \{a, b, c\}$ thì tập mọi tập con là:
$$P(S) = \{\varnothing, \{a\}, \{b\}, \{c\}, \{a, b\}, \{a, c\}, \{b, c\}, \{a, b, c\}\},$$
có $\operatorname{card} S = 3 < \operatorname{card} P(S) = 8$. Do đó tồn tại vô số lực lượng vô hạn khác nhau và không có lực lượng lớn nhất; tuy nhiên tồn tại lực lượng vô hạn bé nhất chính là $\aleph_0$.

### $6^\circ$. Tập hợp đếm được và không đếm được

Cho tập hợp bất kỳ $A$:
1. Nếu tồn tại phép tương ứng một–một từ $A$ đến $\{1, 2, \ldots, n - 1, n\}$ thì $A$ là *tập hợp đếm được hữu hạn* gồm $n$ phần tử.
2. Nếu tồn tại phép tương ứng một–một từ $A$ đến $\mathbb{N}$ thì $A$ là *tập hợp vô hạn đếm được* (các phần tử có thể đánh số bởi mọi số tự nhiên).

**Ví dụ về tập hợp đếm được:**
1. $A = \{1, 4, 9, \ldots, n^2, \ldots\}$ đếm được qua $f(n) = n^2$ ($n = 1, 2, \ldots$).
2. Tập các số dương chẵn và tập các số dương lẻ đếm được qua $f(n) = 2n$ và $f(n) = 2n - 1$ ($n = 1, 2, \ldots$).
3. Tập số nguyên $\mathbb{Z}$ đếm được qua $f(n) = \left[\dfrac{n}{2}\right](-1)^n$ ($n \in \mathbb{N}$), tức là $f(n) = \dfrac{n}{2}$ nếu $n$ chẵn và $f(n) = \dfrac{1 - n}{2}$ nếu $n$ lẻ.
4. Bằng phương pháp đường chéo, Cantor chứng minh tập các số hữu tỷ $\mathbb{Q}$ là đếm được.

Cũng bằng phương pháp đường chéo, Cantor chứng minh định lý về tập không đếm được:

**Định lý (Cantor).** *Tập hợp mọi số thực ở giữa $0$ và $1$ là tập hợp không đếm được.*

Mọi tập hợp tương đương với khoảng $(0, 1)$ đều có lực lượng Continuum ($C$):
1. Mọi đoạn thẳng $[a, b]$ có lực lượng $C$ vì $(0, 1) \sim (a, b)$ qua $y = a + (b - a)x$, $x \in (0, 1)$ (và bổ sung hai đầu mút không đổi lực lượng).
2. Tập số thực $\mathbb{R}$ có lực lượng $C$ vì $(0, 1) \sim \mathbb{R}$ qua phép tương ứng một–một:
$$y = \tan\left((2x - 1)\frac{\pi}{2}\right), \quad x \in (0, 1).$$
3. Tập các số vô tỷ và tập các số siêu việt đều có lực lượng $C$.

---

Khi lý thuyết của Cantor được công nhận rộng rãi, người ta cũng phát hiện một số nghịch lý phát sinh từ việc dùng quá tự do khái niệm tập hợp (như tập mọi tập hợp, hay tập mọi tập hợp không tự chứa mình). Dẫu vậy, Cantor vẫn tin tưởng vững chắc vào nền tảng lý thuyết của mình, còn David Hilbert ca ngợi đây là một trong những đỉnh cao vĩ đại nhất của tư duy toán học thuần túy.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/photos/photo-hilbert.webp' | relative_url }}" alt="Chân dung David Hilbert (1862–1943)">
  <figcaption>David Hilbert (1862–1943)</figcaption>
</figure>

---

[^1]: N. Bourbaki, *LTTH*, 1965, tr. 25 (tiếng Nga).
[^2]: Hoàng Tụy, *LTTH là gì?*, Hà Nội, 1964, tr. 93.
[^3]: Có tài liệu viết nhầm Felix Bernstein thành S. N. Bernstein (1880–1968), nhà toán học vĩ đại Nga.
