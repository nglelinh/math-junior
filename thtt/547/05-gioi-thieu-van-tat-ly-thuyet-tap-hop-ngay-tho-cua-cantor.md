---
layout: thtt_article
title: "Giới thiệu vắn tắt Lý thuyết tập hợp ngây thơ của Cantor"
slug: "05-gioi-thieu-van-tat-ly-thuyet-tap-hop-ngay-tho-cua-cantor"
section: "Lịch sử Toán học"
author: "Nguyễn Thúy Thanh (Trường ĐHKHTN, ĐHQG Hà Nội)"
issue: 547
month: 1
year: 2023
magazine_pages: "16–21"
pages: "16–21"
lang: vi
permalink: /thtt/547/05-gioi-thieu-van-tat-ly-thuyet-tap-hop-ngay-tho-cua-cantor/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/photos/sec-lich-su.webp' | relative_url }}" alt="Chuyên mục Lịch sử Toán học">
</figure>

Lý thuyết tập hợp (LTTH) đã được sáng tạo ra bởi *"G. Cantor, một trong những nhà tư tưởng vĩ đại nhất của thế kỷ XIX"* (B. Russel).

Theo lời *Nikolas Bourbaki* (bút danh của các nhà toán học Pháp thế kỷ XX) thì: *"Ngày nay về mặt lôgic mọi người đều thừa nhận rằng toàn bộ nền toán học hiện đại đều có thể rút ra từ một nguồn duy nhất là LTTH"*[^1].

Lý thuyết tập hợp mà chúng tôi sẽ giới thiệu vắn tắt dưới đây thường được gọi là *"LTTH ngây thơ"*[^2].

## $1^\circ$. Việc định nghĩa khái niệm tập hợp

"Tập hợp là gì?" Ta sẽ không cố tìm trả lời cho câu hỏi này bởi vì khái niệm tập hợp là khái niệm nguyên thủy đến mức ít nhất cho đến ngày nay khó mà đưa ra được định nghĩa chặt chẽ nào về tập hợp.

Có lẽ bạn đọc cũng không cần phải ngạc nhiên về điều đó. Thật vậy, khi một khái niệm $P$ được định nghĩa qua khái niệm $D$ đơn giản hơn thì chính khái niệm $D$ này cũng cần được định nghĩa qua khái niệm $C$ đơn giản hơn nữa mà đến lượt mình nó cũng cần được định nghĩa nhờ khái niệm $B$ còn đơn giản hơn nữa và vân vân... Quá trình "lùi" này không thể vô tận. Do đó có thể quả quyết rằng cuối cùng ta sẽ đi đến khái niệm nguyên thủy hoàn toàn $A$ không thể định nghĩa qua các khái niệm đơn giản hơn: những gì có thể làm được lúc này chỉ có thể là giải thích khái niệm $A$ qua một số ví dụ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/photos/portrait-cantor.webp' | relative_url }}" alt="Georg Cantor (1845–1918)">
  <figcaption>Georg Cantor (1845–1918)</figcaption>
</figure>

Ngay trong cuốn sách của mình *"Cơ sở của LTTH"* (1883) nhà sáng lập thiên tài G. Cantor cũng chỉ viết: *"Nói chung tôi hiểu tập hợp là một cái gì rất nhiều và có thể hình dung nó như một cái thống nhất..."* Đó không phải là Định nghĩa lôgic của khái niệm tập hợp mà chỉ là lời giải thích và mô tả khái niệm đó.

Như vậy ta sẽ không tìm kiếm định nghĩa cho từ "tập hợp". Nhưng ta có thể nói từ "tập hợp" có nghĩa là: *lớp* [lớp các hàm]; *hệ thống* [hệ thống số thực]; *họ* [họ đường cong]; *quần thể* [quần thể di tích]; *bầy* [bầy thiên nga]; *đàn* [đàn sếu bay qua], ...

## $2^\circ$. Cách xác định tập hợp và các phép toán trên tập hợp

Ta xem tập hợp được tạo thành từ các đối tượng hay cá thể. Các đối tượng tạo nên tập hợp được gọi là các *phần tử* của tập hợp. Thông thường các tập hợp được chỉ bằng các chữ cái in hoa $A, B, C, \ldots$ còn các phần tử của tập hợp được chỉ bằng các chữ cái thường $a, b, c, \ldots$

Để chỉ rằng $a$ là phần tử của tập hợp $A$ người ta viết $a \in A$ và đọc là "$a$ thuộc $A$". Nếu $a$ không phải là phần tử của $A$ thì viết $a \notin A$ hoặc $a \bar{\in} A$ và đọc là "$a$ không thuộc $A$". Khi khảo sát các tập hợp ta không loại trừ *tập hợp không chứa phần tử nào* gọi là *tập hợp rỗng* và ký hiệu là $\varnothing$. Chẳng hạn tập hợp nghiệm thực của phương trình $x^2 + 1 = 0$ là rỗng.

Phương pháp đơn giản nhất để xác định một tập hợp là *phương pháp liệt kê* ra tất cả các phần tử của nó và đặt trong dấu ngoặc nhọn $\{a, b, c, \ldots\}$. Cách thứ hai là *chỉ rõ dấu hiệu* để phân biệt các phần tử thuộc tập hợp với các đối tượng không phải là phần tử của nó. Những dấu hiệu này thường được gọi là *thuộc tính đặc trưng*.

Giả sử cho hai tập hợp $A$ và $B$. Từ hai tập hợp này ta nói về quan hệ bằng nhau và các phép toán để thành lập tập hợp mới.

1) *Quan hệ bằng nhau.* Hai tập hợp $A$ và $B$ được xem là bằng nhau và viết $A = B$ nếu chúng bao gồm cùng những phần tử như nhau, nghĩa là $A = B \Leftrightarrow A \subset B$ và $B \subset A$. Nếu hai tập hợp $A$ và $B$ không bằng nhau thì viết $A \ne B$. Điều này có nghĩa rằng trong hai tập hợp $A$ và $B$ có ít nhất một tập hợp chứa một phần tử không có trong tập hợp kia.

2) *Phép hợp (phép cộng).* Hợp của hai tập hợp $A$ và $B$ là tập hợp $C$ gồm tất cả các phần tử thuộc ít nhất một trong hai tập hợp đã cho, ký hiệu $C = A \cup B$. Như vậy $C = A \cup B = \{x : x \in A \text{ hoặc } x \in B\}$.

*Ví dụ 1.* $A = \{0, 2, 4, 6, \ldots, 2n, \ldots\}$ và $B = \{1, 3, 5, \ldots, 2n+1, \ldots\}$. Khi đó $A \cup B = \{0, 1, 2, 3, 4, \ldots, n, \ldots\} = \mathbb{N}$.

3) *Phép giao.* Giao của hai tập hợp $A$ và $B$ là tập hợp $P$ gồm tất cả các phần tử đồng thời thuộc cả $A$ lẫn $B$. Ký hiệu $P = A \cap B = \{x : x \in A \text{ và } x \in B\}$. Nếu $A \cap B = \varnothing$ thì $A$ và $B$ rời nhau.

*Ví dụ 2.* Trong ví dụ 1 ta có $A \cap B = \varnothing$.

4) *Phép trừ.* Hiệu của tập hợp $A$ với tập hợp $B$ là tập hợp $H$ gồm tất cả các phần tử thuộc $A$ nhưng không thuộc $B$. Ký hiệu $H = A \setminus B = \{x : x \in A \text{ và } x \notin B\}$.

*Ví dụ 3.* Trong ví dụ 1 ta có $\mathbb{N} \setminus \{1, 3, 5, \ldots, 2n+1, \ldots\} = \{2, 4, 6, \ldots, 2n, \ldots\}$.

Các phép toán về tập hợp thỏa mãn các định luật thông thường của số học: giao hoán, kết hợp và phân phối. Tuy nhiên nó cũng có những tính chất rất xa lạ với số học:
- i. $A \cup A = A$; $A \cup B = A$ nếu $B \subset A$;
- ii. $A \cap A = A$; $A \cap B = A$ nếu $A \subset B$.

Nếu mỗi phần tử của tập hợp $A$ cũng là phần tử của tập hợp $B$ thì người ta gọi $A$ là *tập hợp con* của $B$ và ký hiệu $A \subset B$. Khi đó người ta nói $A$ bao hàm trong $B$ hay $B \supset A$ và nói $B$ chứa $A$. Từ định nghĩa suy rằng bao giờ cũng có $A \subset A$, tức là $A$ là tập hợp con của chính nó. Cũng theo định nghĩa người ta xem tập hợp rỗng $\varnothing$ là tập hợp con của bất cứ tập hợp $A$ nào. Thật vậy, nếu không như thế thì trong tập hợp $\varnothing$ phải chứa ít nhất một phần tử không chứa trong $A$. Nhưng trong $\varnothing$ phần tử như vậy không tồn tại vì $\varnothing$ là tập hợp không chứa phần tử nào. Nếu đối với hai tập hợp $A$ và $B$ mà $A \subset B$ nhưng $A \ne B$ thì người ta nói rằng $A$ là *tập hợp con thực sự* (THCTS) của tập hợp $B$.

## $3^\circ$. Tập hợp tương đương

Giả sử xét tập hợp $A$ các phần tử tùy ý. Nếu đếm lần lượt các phần tử của tập hợp ấy mà đến một lúc nào đó ta đếm hết được các phần tử của nó thì người ta nói rằng $A$ là *tập hợp hữu hạn* các phần tử và số lượng phần tử của $A$ có thể biểu thị được bởi một số tự nhiên nào đó.

*Ví dụ:*
1) *Tập hợp các chữ cái Tiếng Việt là hữu hạn.*
2) *Trong tác phẩm "Người đếm cát", Archimedes đã tính số lượng hạt cát cần để lấp đầy vũ trụ là hữu hạn và bằng $8\cdot 10^{63}$ (?). Đó là tập hợp hữu hạn.*

Bên cạnh các tập hợp hữu hạn còn có những tập hợp mà khi đếm mãi mãi vẫn còn những phần tử chưa được đếm tới. Tập hợp loại này có tên gọi là *tập hợp vô hạn*. Ở đây tính vô hạn phần tử có thể hiểu là số phần tử của tập hợp vô hạn *nhiều hơn bất cứ một số lượng nào định gán cho nó*... Tập hợp vô hạn đơn giản nhất là tập hợp các số tự nhiên $\mathbb{N}$.

Từ ví dụ giản đơn về *quy tắc sắp xếp chỗ ngồi cho khách trong khán phòng*, nhà toán học thiên tài G. Cantor đã nảy ra một ý niệm thuần toán học là *phép tương ứng*. Quy tắc đó là: mỗi khách sẽ được dành một và chỉ một ghế và mỗi ghế chỉ dành cho một và chỉ một khách ngồi. Từ đây, phép tương ứng đơn trị một - một (gọi tắt là phép tương ứng một - một) của Cantor ra đời. Nó cho phép ông nêu ra:

**Định nghĩa.**
$1^\circ$) *Nếu theo một quy tắc nào đó mỗi phần tử $a$ của tập hợp $A$ đều tương ứng với một và chỉ một phần tử $b$ của tập hợp $B$ và theo quy tắc nào đó mỗi phần tử $b \in B$ đều tương ứng với một và chỉ một phần tử $a \in A$ thì giữa các phần tử của hai tập hợp $A$ và $B$ đã xác lập được một phép tương ứng một - một.*
$2^\circ$) *Nếu giữa các phần tử của hai tập hợp khác nhau $A$ và $B$ có thể xác lập một phép tương ứng một - một thì $A$ và $B$ được gọi là các tập hợp tương đương hay có cùng lực lượng. Ký hiệu: $A \sim B$.*

Quan hệ tương đương này có tính chất phản xạ $A \sim A$, đối xứng: nếu $A \sim B$ thì $B \sim A$ và bắc cầu: nếu $A \sim B$ và $B \sim C$ thì $A \sim C$.

*Ví dụ:*
1) *Hai tập hợp hữu hạn tương đương khi và chỉ khi số phần tử của chúng bằng nhau.*
2) *Tập hợp mọi số tự nhiên $\mathbb{N}$ tương đương với tập hợp mọi số chẵn với phép tương ứng một - một là $f(n) = 2n$ với $n = 0, 1, 2, \ldots$*
3) *Tập hợp mọi số tự nhiên $\mathbb{N}$ tương đương với tập hợp mọi số nguyên $\mathbb{Z}$ với phép tương ứng một - một là*
$$y = \left[\frac{x}{2}\right](-1)^x$$
*trong đó $x \in \mathbb{N},\ y \in \mathbb{Z}$, $[\alpha]$ là phần nguyên của số $\alpha$.*

Ví dụ thứ hai vừa nêu là rất đặc biệt: đó là tập hợp vô hạn $\mathbb{N} = \{0, 1, 2, \ldots, n, \ldots\}$ lại *tương đương với một tập hợp con thực sự của nó* là tập hợp các số dương chẵn. Tính chất này hoàn toàn không có đối với các tập hợp hữu hạn. Điều này đã gợi ý cho R. Dedekind đưa ra định nghĩa mới về tập hợp vô hạn.

**Định nghĩa (R. Dedekind).** *Một tập hợp được gọi là vô hạn nếu nó chứa một tập hợp con thực sự tương đương với nó.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/photos/portrait-dedekind.webp' | relative_url }}" alt="Richard Dedekind (1831–1916)">
  <figcaption>Richard Dedekind (1831–1916)</figcaption>
</figure>

## $4^\circ$. Lực lượng của tập hợp

Người sáng lập LTTH — G. Cantor đã nêu ra định nghĩa sau đây.

**Định nghĩa.** *Giả sử mọi tập hợp $A, B, \ldots$ được phân thành các lớp sao cho hai tập hợp ở cùng một lớp khi và chỉ khi chúng tương đương nhau. Người ta xác lập sự tương ứng mỗi lớp tập hợp ấy một dấu hiệu $\alpha$ nào đó và sẽ gọi nó là lực lượng của tập hợp bất kỳ của lớp này. Ký hiệu lực lượng của tập hợp $A$ là $\operatorname{card} A = \alpha$, trong đó $\operatorname{card}$ là phần đầu của từ cardinal có nghĩa là bản số.*

Ta nêu ra ví dụ áp dụng sau đây. Giả sử lớp chứa tập hợp $A = \{a, b, c\}$ được đặt tương ứng với dấu hiệu "3". Khi đó có thể nói rằng tập hợp bất kỳ tương đương với tập hợp $A$ (nói một cách đơn giản là bất cứ tập hợp nào gồm $3$ phần tử) đều có lực lượng là $3$.

Như vậy: dấu hiệu được gán cho lớp tập hợp tương đương nhau có thể *xem như ký hiệu lực lượng* của tập hợp đã cho. Từ định nghĩa và ví dụ suy rằng nếu lớp đã cho gồm các tập hợp tương đương $A, B, C, \ldots, E$ và lớp này được đặt tương ứng với bản số $\alpha$ thì
$$\alpha = \operatorname{card} A,\ \alpha = \operatorname{card} B,\ \alpha = \operatorname{card} C,\ \ldots,\ \alpha = \operatorname{card} E.$$

Từ những lý giải ở trên ta có thể kết luận: lực lượng của một tập hợp là biểu thị một *cái chung của nó và của mọi tập hợp tương đương với nó*. Đối với các tập hợp hữu hạn lực lượng chính là số phần tử của nó. Đối với các tập hợp vô hạn khái niệm "số phần tử" là không có nghĩa. Do đó ta chỉ có thể nói đến lực lượng của nó. Từ đó, lực lượng là sự khái quát hóa tự nhiên của khái niệm số lượng.

Nếu hai tập hợp $A$ và $B$ không tương đương với nhau thì ta sẽ gán cho chúng *các dấu hiệu phân biệt nhau* $\alpha$ và $\beta$ ($\alpha \ne \beta$), nghĩa là ta nói rằng các tập hợp này là lực lượng không bằng nhau.

Nhờ những phát hiện tinh vi của mình G. Cantor đã bắt đầu vén dần cái màn bí mật của cái vô hạn. Ông đã đi đến kết luận có ít nhất là hai kiểu vô hạn: *vô hạn đếm được* và *vô hạn không đếm được*. *Vô hạn kiểu thứ nhất:* đó là cái vô hạn của tập hợp số tự nhiên và của mọi tập hợp tương đương với nó, gọi là *các tập hợp đếm được*. Lực lượng của các tập hợp đếm được gọi là *lực lượng đếm được* và được ký hiệu là $\aleph_0$ (alép-zero). Đó là chữ cái đầu tiên trong bảng chữ cái của người Do Thái.

*Kiểu vô hạn thứ hai:* đó là loại vô hạn của các đoạn thẳng của đường thẳng. Lực lượng của các tập hợp này được gọi là *lực lượng Continuum*, trong đó *Continuum* có nghĩa là liên tục. Lực lượng *Continuum* được ký hiệu là $C$.

## $5^\circ$. So sánh các lực lượng. Các định lý cơ bản về LTTH ngây thơ

Sau khi nêu ra định nghĩa lực lượng, một vấn đề tự nhiên đặt ra là so sánh các lực lượng của các tập hợp vô hạn. Đầu tiên Cantor nêu ra:

**Định nghĩa.** *Giả sử các tập hợp $A$ và $B$ có lực lượng tương ứng là $\alpha$ và $\beta$. Khi đó, nếu*
*i) $A$ và $B$ không tương đương,*
*ii) nhưng tập hợp $B$ có chứa tập hợp con $B^* \sim A$*
*thì người ta nói rằng tập hợp $B$ có lực lượng lớn hơn, còn tập hợp $A$ có lực lượng bé hơn và viết $\alpha < \beta,\ \beta > \alpha$.*

Chẳng hạn, nếu $A = \{a_1, \ldots, a_{32}\}$ và $B = \{b_1, \ldots, b_{49}\}$ thì $\operatorname{card} A = 32,\ \operatorname{card} B = 49$. Rõ ràng là $A$ không tương đương với $B$ nhưng $A \sim B^* = \{b_1, \ldots, b_{32}\} \subset B$. Do đó $\operatorname{card} A < \operatorname{card} B$.

Trong LTTH "ngây thơ" hai thành tựu sau đây được xem là tinh vi nhất.

**Định lý Cantor – Bernstein.** *Nếu mỗi tập hợp trong hai tập hợp cho trước là tương đương với một tập hợp con thực sự của tập hợp kia thì chúng tương đương với nhau và có cùng lực lượng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/photos/portrait-bernstein.webp' | relative_url }}" alt="Felix Bernstein (1878–1956)">
  <figcaption>Felix Bernstein (1878–1956)</figcaption>
</figure>

Trong một thời gian dài G. Cantor đã không thành công trong việc chứng minh định lý này. Ông đã thông báo điều này cho R. Dedekind. Đến đầu thập niên chín mươi của thế kỷ XIX một sinh viên trẻ của R. Dedekind là Felix Bernstein[^3] (1878–1956) đã chứng minh thành công. Như vậy G. Cantor đã giải quyết trọn vẹn điều kiện để hai tập hợp có lực lượng bằng nhau.

Tiếp theo, G. Cantor đã chứng minh Định lý tồn tại vô số các lực lượng khác nhau của các tập hợp vô hạn. Đó là:

**Định lý Cantor (1878).** *Lực lượng của tập hợp mọi tập hợp con của tập hợp không rỗng bất kỳ cho trước là lớn hơn lực lượng của chính tập hợp đó.*

Qua định lý này, Cantor còn chỉ ra "thuật toán" tìm tập hợp có lực lượng lớn hơn tập hợp đã cho. Chẳng hạn, xét tập hợp $S = \{a, b, c\}$. Khi đó tập hợp mọi tập hợp con của $S$ sẽ là
$$P(S) = \{\varnothing, \{a\}, \{b\}, \{c\}, \{a, b\}, \{a, c\}, \{b, c\}, \{a, b, c\} \}.$$
Rõ ràng là $\operatorname{card} S = 3 < \operatorname{card} P(S) = 8$.

Từ đó tồn tại các lực lượng lớn hơn lực lượng bất kỳ cho trước. Do đó *không có lực lượng nào là lớn nhất*. Nhưng rồi một câu hỏi khác lại nảy ra: *Có tồn tại hay không lực lượng bé nhất?* và G. Cantor đã trả lời rằng: *Có tồn tại! Đó chính là lực lượng alep-zero!*

## $6^\circ$. Tập hợp đếm được và không đếm được

Giả sử cho tập hợp bất kỳ $A$. Khi đó:
1) Nếu tồn tại một phép tương ứng một - một từ $A$ đến tập hợp $\{1, 2, \ldots, n - 1, n\}$ thì $A$ được gọi là tập hợp đếm được hữu hạn gồm $n$ phần tử.
2) Nếu tồn tại một phép tương ứng một - một từ $A$ đến $\mathbb{N}$ thì $A$ được gọi là tập hợp vô hạn đếm được. Nói một cách khác, một tập hợp được gọi là đếm được nếu các phần tử của nó có thể đánh số bởi mọi số tự nhiên.

*Ví dụ:*
1) *Tập hợp $A = \{1, 4, 9, \ldots, n^2, \ldots\}$ là tập hợp đếm được với phép tương ứng một - một là $f(n) = n^2,\ n = 1, 2, \ldots$*
2) *Tập hợp mọi số dương chẵn và tập hợp mọi số dương lẻ đều là những tập hợp đếm được với phép tương ứng một - một lần lượt là $f(n) = 2n$ và $f(n) = 2n - 1,\ n = 1, 2, \ldots$*
3) *Tập hợp các số nguyên $\mathbb{Z}$ là đếm được với phép tương ứng một - một là $f(n) = \left[\dfrac{n}{2}\right](-1)^n,\ n \in \mathbb{N}$ trong đó $[\beta]$ là phần nguyên của số $\beta$, hay $f(n) = \dfrac{n}{2}$ nếu $n$ chẵn và bằng $\dfrac{1 - n}{2}$ nếu $n$ lẻ.*
4) *Sử dụng phương pháp đường chéo do mình đề ra Cantor đã chứng minh rằng tập hợp các số hữu tỷ $\mathbb{Q}$ là đếm được.*

Vẫn với phương pháp đường chéo, G. Cantor đã chứng minh định lý cơ bản về tập hợp không đếm được. Đó là:

**Định lý (Cantor).** *Tập hợp mọi số thực ở giữa $0$ và $1$ là tập hợp không đếm được.*

Và người ta gọi một tập hợp tương đương với tập hợp các số thực trong khoảng $(0, 1)$ là tập hợp lực lượng *Continuum* hay lực lượng $C$, trong đó $C$ là chữ cái đầu của từ *Continuum* nghĩa là liên tục.

*Ví dụ:*
1) *Mọi đoạn thẳng $[a, b]$ đều có lực lượng $C$ vì rằng $(0, 1) \sim [a, b]$ với phép tương ứng một - một là $y = a + (b - a)x,\ x \in (0, 1)$.*
2) *Tập hợp mọi số thực $\mathbb{R}$ có lực lượng $C$ vì $(0, 1) \sim \mathbb{R}$ với phép tương ứng một - một là $y = \tan(2x - 1)\dfrac{\pi}{2},\ x \in (0, 1)$.*
3) *Người ta cũng đã chứng minh rằng tập hợp các số vô tỷ và tập hợp các số siêu việt đều có lực lượng $C$.*

Vào thời điểm khi các thành tựu của G. Cantor được thừa nhận một cách rộng rãi và triệt để thì người ta phát hiện ra một số nghịch lý đầu tiên do sử dụng quá ư tự do các khái niệm về tập hợp (như tập hợp mọi tập hợp có thể có hay tập hợp không tự chứa nó như một phần tử là những tập hợp không tồn tại).

Nhưng Cantor vẫn giữ niềm tin vào lý thuyết của mình và tuyên bố: *"Tôi tin LTTH của tôi chắc chắn như tảng đá"*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/photos/portrait-hilbert.webp' | relative_url }}" alt="David Hilbert (1862–1943)">
  <figcaption>David Hilbert (1862–1943)</figcaption>
</figure>

Còn D. Hilbert thì khẳng định: *"Tôi hình dung rằng đây là đóa hoa tuyệt trần nhất của tư duy toán học và là một trong những thành tựu vĩ đại nhất của hoạt động con người trong lĩnh vực tư duy thuần túy".*

[^1]: N. Bourbaki, *LTTH*, 1965, tr. 25 (tiếng Nga).
[^2]: Hoàng Tụy, *LTTH là gì?*, Hà Nội, 1964, tr. 93.
[^3]: Có tài liệu viết nhầm Felix Bernstein thành S. N. Bernstein (1880–1968) là nhà Toán học vĩ đại Nga.
