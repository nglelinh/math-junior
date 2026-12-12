---
layout: thtt_article
title: "Phương pháp đếm bằng hai cách trong các bài toán tổ hợp ở THCS"
slug: "phuong-phap-dem-bang-hai-cach-trong-cac-bai-toan-to-hop-o-thcs"
section: "Dành cho Trung học Cơ sở"
author: "Cao Văn Dũng (GV THPT chuyên Hà Nội – Amsterdam), Nguyễn Đức Hải (GV Trường Liên cấp TH, THCS Ngôi Sao, Hà Nội)"
issue: 571
month: 1
year: 2025
magazine_pages: "1–4"
pages: "1–4"
lang: vi
permalink: /thtt/571/phuong-phap-dem-bang-hai-cach-trong-cac-bai-toan-to-hop-o-thcs/
---

Với một tập hợp $S$ hữu hạn, có hai phép đếm số phần tử của $S$. Phép đếm thứ nhất cho kết quả $m$, phép đếm thứ hai cho kết quả $n$. Thế thì ta có ngay $m = n$. Nguyên lý đếm bằng hai cách tưởng chừng hết sức đơn giản và dễ hiểu này lại là chìa khóa của những bài toán Tổ hợp hay, đẹp và hóc búa. Trong khuôn khổ bài viết này, các tác giả chỉ giới hạn với các bài toán Tổ hợp ở cấp THCS.

Trước tiên, ta cần điểm qua các kiến thức đầu tiên về phép đếm sẽ được sử dụng trong bài viết:

- **Quy tắc cộng:** *Một công việc có hai phương án: phương án $A$ có $m$ cách thực hiện, phương án $B$ có $n$ cách thực hiện, thì để làm công việc đó, có tất cả $m + n$ cách thực hiện.*
- **Quy tắc nhân:** *Một công việc có hai công đoạn: công đoạn thứ nhất có $m$ cách thực hiện, với mỗi công đoạn đó công đoạn thứ hai có $n$ cách thực hiện. Vậy để làm công việc đó, có tất cả $m \cdot n$ cách thực hiện.*
- *Số tập con có $2$ phần tử của một tập có $n$ phần tử ($n \in \mathbb{N}, n \ge 2$) là $\dfrac{n(n - 1)}{2}$.*

Ta xét bài toán đầu tiên:

**Bài 1.** *Lớp 9A có $45$ học sinh. Biết rằng mỗi học sinh thích đúng $2$ môn thể thao, và mỗi môn thể thao là sở thích của đúng $18$ bạn học sinh trong lớp. Hỏi số môn thể thao mà các bạn học sinh lớp 9A thích là bao nhiêu?*

**Phân tích.** Gọi số môn thể thao là $m$. Một cách trực quan, ta có thể "phiên dịch" ngôn ngữ của bài toán thành một bảng hình chữ nhật có $m$ hàng và $45$ cột như dưới đây:

| Môn \ HS | 1 | 2 | 3 | 4 | ... | 45 |
|---|---|---|---|---|---|---|
| 1 | x | x | | x | | |
| 2 | x | | x | | | x |
| ... | | | | x | | |
| $m$ | | x | x | | | x |

Ta đánh dấu "x" vào giao của cột $a$ và hàng $b$, nếu bạn học sinh thứ $a$ thích môn thể thao thứ $b$.

Có $45$ học sinh, mỗi học sinh thích đúng $2$ môn thể thao, nên số dấu "x" được đánh trên bảng là $45 \cdot 2 = 90$ (dấu).

Mặt khác, do mỗi môn thể thao có đúng $18$ bạn học sinh yêu thích, nên mỗi hàng của bảng có đúng $18$ dấu "x", do đó số hàng của bảng (giá trị của $m$) là $90 : 18 = 5$ (hàng).

Vậy có đúng $5$ môn thể thao. Bây giờ, ta hãy quan sát lời giải sau:

**Lời giải.** Ta đếm số lượng các bộ $(A, B)$, trong đó học sinh $A$ thích môn thể thao $B$. Giả sử kết quả đếm là $S$. Ta có hai cách đếm như sau:

*Cách 1: Đếm theo $A$.*

Vì có tất cả $45$ học sinh nên có tất cả $45$ cách chọn $A$. Với mỗi cách chọn $A$, có tất cả $2$ cách chọn $B$ (vì mỗi học sinh thích đúng $2$ môn thể thao). Do đó, theo quy tắc nhân, $S = 45 \cdot 2 = 90$.

*Cách 2: Đếm theo $B$.*

Gọi số môn thể thao là $m$ thì có $m$ cách chọn $B$. Với mỗi cách chọn $B$, có đúng $18$ cách chọn $A$. Do đó, theo quy tắc nhân thì $S = m \cdot 18$.

So sánh hai cách đếm, ta có $18m = 90$, hay $m = 5$.

**Bình luận.** Số các bộ $(A, B)$ mà lời giải trên đề cập đến, chính là số dấu "x" trong Phân tích ta đã làm ở trên. Tuy rằng số bộ $(A, B)$ là một khái niệm khó tưởng tượng, nhưng ở những bài toán phức tạp hơn, nó lại tỏ ra rất hữu hiệu. Ta hãy xem tiếp thí dụ sau đây:

**Bài 2.** *Một lớp học có $25$ học sinh. Thầy giáo muốn giao cho lớp một số đề tài nghiên cứu Toán học, sao cho mỗi đề tài có $5$ bạn phụ trách, và hai bạn bất kì trong lớp làm chung nhau đúng một đề tài. Hỏi thầy giáo đã giao bao nhiêu đề tài?*

**Lời giải.** Ta gọi $S$ là số bộ $(\{A; B\}, C)$, trong đó $A, B$ là hai học sinh cùng phụ trách đề tài $C$.

*Cách 1: Đếm theo tập $\{A; B\}$.* Số cách chọn $2$ bạn (không kể đến thứ tự) từ $25$ bạn là $\dfrac{25 \cdot 24}{2} = 300$.

Vì mỗi cặp học sinh bất kì đều làm chung nhau đúng $1$ đề tài nên $S = 300$.

*Cách 2: Đếm theo $C$.* Có tất cả $m$ đề tài, mỗi đề tài có $5$ bạn phụ trách, nên số cặp $\{A; B\}$ cùng làm đề tài $C$ là $\dfrac{5 \cdot 4}{2} = 10$ (cặp). Từ đó $S = 10m$.

Do đó: $10m = 300$, suy ra $m = 30$.

Vậy thầy giáo đã giao $30$ đề tài.

**Bình luận.** Trong lời giải trên, ta cần đếm số tập $\{A; B\}$ là số tập con có hai phần tử của tập có $25$ phần tử. Sở dĩ ta đếm như vậy vì không cần quan tâm đến thứ tự hai bạn học sinh $A, B$. Nói cách khác, tập $\{A; B\}$ và $\{B; A\}$ ta tính là một. Nếu tính đến thứ tự, ta sẽ đếm bộ $(A, B)$ và $(B; A)$, kết quả phải là $25 \cdot 24 = 600$.

Ngoài các bài toán thiết lập đẳng thức, phương pháp đếm bằng hai cách còn có thể dùng để chứng minh bất đẳng thức và giải các bài toán cực trị tổ hợp. Ta xem xét thí dụ sau đây:

**Bài 3.** *Một nhóm gồm $k$ ($k \in \mathbb{N}, k \ge 2$) học sinh vào quán ăn và chọn món. Biết rằng thực đơn của quán có đúng $10$ món, mỗi học sinh chọn đúng $5$ món và hai bạn bất kì chọn giống nhau không quá $2$ món. Chứng minh rằng $k \le 6$.*

**Lời giải.** Gọi $S$ là số bộ $(\{A; B\}, C)$, trong đó hai học sinh $A, B$ cùng chọn món ăn $C$.

*Cách 1: Đếm theo tập $\{A; B\}$:* Có $\dfrac{k(k - 1)}{2}$ cặp học sinh, ứng với mỗi cặp có không quá $2$ cách để chọn món ăn $C$, nên $S \le \dfrac{k(k - 1)}{2} \cdot 2 = k(k - 1)$.

*Cách 2: Đếm theo $C$:* Ta gọi $x_1, x_2, \dots, x_{10}$ lần lượt là số học sinh chọn món thứ $1, 2, \dots, 10$.

Vì có $k$ học sinh mà mỗi học sinh chọn đúng $5$ món nên $x_1 + x_2 + \dots + x_{10} = 5k$.

Ta tiến hành đếm $S$: Với $C$ là món thứ nhất, ta có $\dfrac{x_1(x_1 - 1)}{2}$ tập $\{A; B\}$. Tương tự với các món số $2, 3, \dots, 10$ và cộng lại, ta được:
$$S = \frac{1}{2}(x_1^2 + x_2^2 + \dots + x_{10}^2) - \frac{1}{2}(x_1 + x_2 + \dots + x_{10}).$$

Áp dụng BĐT Bunyakovsky, ta có:
$$S \ge \frac{1}{20}(x_1 + x_2 + \dots + x_{10})^2 - \frac{1}{2}(x_1 + x_2 + \dots + x_{10}).$$

Thay $x_1 + x_2 + \dots + x_{10} = 5k$, ta được:
$$S \ge \frac{5k^2}{4} - \frac{5k}{2}.$$

So sánh hai cách đếm, ta thấy:
$$k(k - 1) \ge \frac{5k^2}{4} - \frac{5k}{2}, \text{ dẫn đến } k \le 6.$$

**Bình luận.** Điều phức tạp của bài toán này là mỗi món ăn không có cùng một số lượng học sinh chọn. Vì thế thay vì dùng quy tắc nhân, ta bắt buộc phải gọi các ẩn $x_1, x_2, \dots, x_{10}$ và đánh giá BĐT như trên. Để bài toán trở nên trọn vẹn hơn, ta cần tìm điều kiện để đẳng thức $k = 6$ xảy ra. Phần này xin dành cho bạn đọc.

**Bài 4** *(Đề thi thử vào lớp 10 chuyên Toán, THPT chuyên ĐHSP Hà Nội, năm học 2022–2023).* *Một trường học có $2020$ học sinh nam và $2020$ học sinh nữ. Trong trường, người ta có tổ chức một số câu lạc bộ, biết rằng mỗi học sinh tham gia không quá $16$ câu lạc bộ và mỗi cặp gồm một học sinh nam và một học sinh nữ bất kì thì cùng tham gia vào ít nhất một câu lạc bộ. Chứng minh rằng có một câu lạc bộ trong trường mà trong đó có ít nhất $64$ học sinh nam và $64$ học sinh nữ.*

**Lời giải.** Giả sử phản chứng, không tồn tại câu lạc bộ nào chứa ít nhất $64$ nam và ít nhất $64$ nữ.

Gọi $S$ là số bộ $((B, G), C)$ trong đó bạn nam $B$ và bạn nữ $G$ cùng tham gia vào câu lạc bộ $C$. Ta đếm $S$ bằng hai cách:

*Cách 1: Đếm theo bộ $(B, G)$.* Vì có $2020$ bạn nam và $2020$ bạn nữ nên theo quy tắc nhân, có tất cả $2020^2$ bộ $(B, G)$. Ứng với mỗi bộ này, ta chọn được ít nhất một câu lạc bộ $C$, do đó $S \ge 2020^2$.

*Cách 2: Đếm theo $C$.* Ta xét hai khả năng của $C$:
- Khả năng 1: $C$ chứa không quá $63$ bạn nam. Có $2020$ cách chọn $G$, mỗi cách chọn $G$ có không quá $16$ cách chọn $C$ và mỗi cách chọn $C$ có không quá $63$ cách chọn $B$. Số bộ cần đếm của khả năng này không vượt quá $2020 \cdot 16 \cdot 63$.
- Khả năng 2: $C$ chứa từ $64$ bạn nam trở lên. Theo giả sử phản chứng, $C$ có không quá $63$ bạn nữ. Có $2020$ cách chọn $B$, mỗi cách chọn $B$ có không quá $16$ cách chọn $C$ và mỗi cách chọn $C$ có không quá $63$ cách chọn $G$. Số bộ cần đếm của khả năng này không vượt quá $2020 \cdot 16 \cdot 63$.

Theo quy tắc cộng, ta có:
$$S \le 2020 \cdot 16 \cdot 63 + 2020 \cdot 16 \cdot 63.$$

So sánh hai cách đếm, dẫn đến:
$$2020^2 \le 2 \cdot 2020 \cdot 16 \cdot 63 \iff 1010 \le 16 \cdot 63 = 1008, \text{ mâu thuẫn.}$$

Vậy giả sử là sai, tức là phải tồn tại một câu lạc bộ chứa ít nhất $64$ nam và $64$ nữ.

**Bài 5.** *Viết các số $1, 2, \dots, 10$ vào một bảng ô vuông $10 \times 10$, mỗi số xuất hiện đúng $10$ lần. Chứng minh rằng tồn tại một cột hoặc một hàng của bảng chứa ít nhất $4$ số phân biệt.*

**Lời giải.** Giả sử phản chứng, mỗi hàng và mỗi cột của bảng đều chứa không quá $3$ số phân biệt. Gọi $T$ là số cặp $(A, b)$, trong đó $A$ là một hàng hoặc một cột và $b$ là số xuất hiện trên hàng (cột) $A$. Ta đếm $T$ theo $2$ cách:

*Cách 1:* Có $20$ cách chọn $A$, mỗi cách chọn $A$ có không quá $3$ cách chọn $b$ nên $T \le 20 \cdot 3 = 60$.

*Cách 2:* Có $10$ cách chọn $b$. Giả sử trên bảng có $m$ hàng và $n$ cột chứa số $b$ thì số lượng số $b$ trên toàn bộ bảng là:
$$10 \le mn \le \frac{1}{4}(m + n)^2 \Rightarrow m + n \ge 7.$$

Tức là ứng với mỗi cách chọn $b$ có ít nhất $7$ cách chọn $A$, từ đó $T \ge 10 \cdot 7 = 70$. So sánh hai cách đếm ta thấy mâu thuẫn. Vậy giả sử là sai, tức là tồn tại một cột hoặc một hàng của bảng chứa ít nhất $4$ số phân biệt.

Bây giờ, ta hãy xem xét một bài toán Hình học Tổ hợp.

**Bài 6.** *Cho $2023$ điểm trên mặt phẳng, không có ba điểm nào thẳng hàng. Chứng minh số tam giác có ba đỉnh là ba điểm đã cho, và có diện tích bằng $1$ không vượt quá $4046 \cdot 674$ tam giác.*

**Lời giải.** Gọi $S$ là số các bộ $(AB, C)$ trong đó $A, B, C$ là ba trong số các điểm đã cho và tam giác $ABC$ có diện tích bằng $1$.

Chọn đoạn thẳng $AB$, ta có:
$$\frac{2023 \cdot 2022}{2} = 1011 \cdot 2023 \text{ (cách).}$$

Với mỗi cách chọn $AB$, ta cần tìm các điểm $C$ thỏa mãn. Để diện tích tam giác $ABC$ bằng $1$, thì khoảng cách từ $C$ đến $AB$ phải bằng $\dfrac{2}{AB}$, tức là $C$ phải nằm trên hai đường thẳng song song với $AB$. Tuy nhiên vì không có ba điểm nào thẳng hàng nên số điểm $C$ có thể chọn được không quá $4$. Do đó $S \le 1011 \cdot 2023 \cdot 4$.

Với mỗi tam giác thỏa mãn, có thể tạo ra $3$ bộ $(AB, C)$ như trên, do đó số tam giác là:
$$\frac{S}{3} \le 337 \cdot 2023 \cdot 4 = 4046 \cdot 674 \text{ (tam giác).}$$

**Bình luận.** Một cách chọn khéo léo đối tượng cần đếm sẽ giải quyết được bài toán. Dữ kiện diện tích không ảnh hưởng đến kết quả bài toán. Với bài toán tổng quát cho $n$ điểm, số tam giác có diện tích $A$ cho trước không vượt quá $\dfrac{2n(n - 1)}{3}$.

Cuối cùng là một số bài tập tự luyện.

### BÀI TẬP TỰ LUYỆN

**Bài 1.** Một lớp học có $45$ học sinh. Thầy giáo muốn giao cho lớp một số đề tài nghiên cứu Toán học, sao cho mỗi đề tài có $5$ bạn phụ trách, nhưng hai bạn bất kì trong lớp không được chung nhau quá một đề tài.
a) Chỉ ra một cách sắp xếp các bạn học sinh để phụ trách $11$ đề tài.
b) Chứng minh rằng thầy giáo không thể giao cho lớp quá $100$ đề tài.

**Bài 2.** Trên mặt phẳng cho $n$ điểm phân biệt và $10$ đường thẳng phân biệt, biết rằng mỗi đường thẳng đi qua đúng $10$ điểm đã cho. Gọi $x_i$ ($1 \le i \le n$) là số đường thẳng đi qua điểm thứ $i$ trong số $n$ điểm đã cho.
a) Tính tổng $x_1 + x_2 + \dots + x_n$.
b) Chứng minh $n > 50$.

**Bài 3** *(Đề chọn HSG Toán 9 quận Hoàn Kiếm, Hà Nội, năm học 2023–2024).* Cho bảng ô vuông $n \times n$ ($n \in \mathbb{N}, n \ge 4$). Ta tiến hành điền vào mỗi ô vuông $1 \times 1$ của bảng một số nguyên (các số được điền không nhất thiết phân biệt) thỏa mãn tổng các số trong mỗi mảng $3 \times 3$ luôn dương, đồng thời tổng các số trong mỗi mảng $4 \times 4$ luôn âm.
a) Chỉ ra một cách điền số thỏa mãn với $n = 5$.
b) Tìm giá trị lớn nhất của $n$ để tồn tại một cách điền số thỏa mãn.

**Bài 4** *(Đề chọn HSG Toán 9 thành phố Hà Nội, năm học 2022–2023).* Cho đa giác đều $A_1 A_2 \dots A_{2023}$. Gọi $S$ là tập hợp các trung điểm của các đoạn thẳng $A_i A_j$ ($1 \le i < j \le 2023$) và $M$ là tổng độ dài của tất cả các đoạn thẳng có hai đầu mút là hai điểm thuộc $S$. Gọi $N$ là tổng độ dài của tất cả các đoạn thẳng $A_i A_j$ ($1 \le i < j \le 2023$). Chứng minh $M < 1011^2 N$.

**Bài 5** *(Đề thi Olympic Toán Quốc tế IMO 1998).* Trong một cuộc thi, có $a$ thí sinh và $b$ giám khảo, với $b \ge 3$ và là số lẻ. Mỗi giám khảo chỉ có thể đánh giá thí sinh một trong hai khả năng "đỗ" hoặc "trượt". Giả sử rằng với hai giám khảo bất kỳ, họ đánh giá giống nhau ở nhiều nhất $k$ thí sinh. Chứng minh rằng $\dfrac{k}{a} \ge \dfrac{b - 1}{2b}$.
