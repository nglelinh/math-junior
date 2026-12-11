---
layout: thtt_article
title: "Tô màu điểm trong bài toán tổ hợp"
slug: "08-to-mau-diem-trong-bai-toan-to-hop"
section: "Phương pháp giải toán"
author: "Cao Nguyễn Minh Hiền – Cao Minh Quang (GV THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
issue: 570
month: 12
year: 2024
magazine_pages: "32–42"
lang: vi
permalink: /thtt/570/08-to-mau-diem-trong-bai-toan-to-hop/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/photos/sec-ppgiaitoan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Tô màu và phủ hình là một mảng quan trọng của toán tổ hợp. Ngoài những dạng toán phủ hình chúng ta còn gặp nhiều bài toán về tô màu một số số, một số điểm nào đó của tập hợp. Đa số các bài toán này không có cách giải tổng quát, nên học sinh rất khó khăn khi tiếp cận và trình bày lời giải. Trong bài viết này, chúng tôi tổng hợp, hệ thống, phân tích cách tiếp cận và khai thác giả thiết chuỗi bài toán có nội dung *"Tô màu điểm"* nhằm phục vụ cho công tác bồi dưỡng học sinh giỏi đạt hiệu quả cao nhất.

Việc giải quyết bài toán *"Tô màu điểm"* cần sử dụng một số phương pháp quen thuộc của toán hình học tổ hợp. Do đó, học sinh cần được chuẩn bị kiến thức và kỹ năng vận dụng một cách thành thạo một số nguyên lý và các phương pháp thường gặp như: nguyên lý quy nạp; nguyên lý Dirichlet; nguyên lý cực hạn; nguyên lý bất biến; phương pháp đếm bằng hai cách; phương pháp phản chứng,...

Kỹ thuật tô màu điểm được sử dụng qua nhiều bài toán, chúng ta cùng xem xét một số mô hình cụ thể như sau:

---

**Bài toán 1.** *Cho $50$ điểm trên mặt phẳng mà không có ba điểm nào thẳng hàng. Mỗi điểm trong số các điểm này được tô bởi một trong bốn màu: xanh, đỏ, tím, vàng. Chứng minh có một màu được tô cho cả ba đỉnh của ít nhất $130$ tam giác không cân.*

**Phân tích.** Ở đây có $50$ điểm được tô bởi $4$ màu khác nhau, và yêu cầu cần đạt là xác định được số tam giác có ba đỉnh cùng màu. Qua phép chia này, giáo viên gợi ý cho học sinh hướng bài toán về theo nguyên lý Dirichlet một cách khá tự nhiên, nhằm cố định số điểm cùng màu, từ đó đếm số tam giác, số tam giác cân từ các điểm này. Cuối cùng dùng nguyên lý bù trừ để suy ra số các tam giác không cân.

**Lời giải.** Do $50 = 4 \cdot 12 + 2$ nên theo nguyên lý Dirichlet thì có ít nhất $13$ điểm được tô cùng một màu. Các điểm này tạo nên $C_{13}^2 = 78$ đoạn thẳng và $C_{13}^3 = 286$ tam giác. Rõ ràng với mỗi đoạn thẳng $AB$, ta sẽ có tối đa $2$ tam giác cân có đáy là $AB$. Vì nếu không, chẳng hạn có ba tam giác $ABC, ABD, ABE$ cân thì ba đỉnh $C, D, E$ sẽ thẳng hàng, mâu thuẫn.

Do đó, có tối đa $78 \cdot 2 = 156$ tam giác cân trong số các tam giác đã tạo thành từ hệ điểm đề cho và tương ứng sẽ có ít nhất $286 - 156 = 130$ tam giác không cân.

---

**Bài toán 2.** *Mỗi điểm trong số $2009$ điểm cho trước trên mặt phẳng được tô bởi một trong hai màu: xanh hoặc đỏ. Biết rằng mỗi đường tròn đơn vị có tâm màu xanh đi qua đúng hai điểm đỏ. Hỏi có nhiều nhất bao nhiêu điểm xanh?*

**Phân tích.** Bài toán này đòi hỏi học sinh làm rõ mối quan hệ giữa các đường tròn đơn vị có tâm xanh với các điểm màu đỏ được chứa trong nó. Dùng quy tắc nhân có thể đếm được số cặp điểm màu đỏ và tương ứng với số đường tròn tâm xanh. Từ đó đánh giá được tổng số điểm xanh đỏ trên mặt phẳng. Điểm sáng trong bài toán này là chỉ ra một cách tô màu thỏa đề bài, chính là mô hình mà $45$ điểm đỏ được xếp trên một đoạn thẳng có độ dài bằng $1$.

**Lời giải.** Rõ ràng mỗi cặp điểm đỏ thuộc tối đa hai đường tròn có tâm màu xanh. Gọi $n$ là số điểm đỏ thì số cặp tương ứng là $\frac{n(n - 1)}{2}$ và sẽ không có quá $n(n - 1)$ đường tròn có tâm xanh. Suy ra tổng số điểm không vượt quá $n(n - 1) + n = n^2$ điểm. Do đó, $n^2 \ge 2009$ hay $n \ge 45$. Khi đó, số điểm xanh không vượt quá $2009 - 45 = 1964$ điểm.

Ta sẽ chỉ ra cách xây dựng mô hình thỏa mãn đề bài như sau: Xếp $45$ điểm đỏ phân biệt lên một đoạn thẳng có độ dài bằng $1$. Sau đó vẽ $45$ đường tròn đơn vị có tâm đỏ. Rõ ràng chúng sẽ đôi một cắt nhau và các giao điểm đều phân biệt. Tổng số giao điểm là $2 C_{45}^2 = 1980$.

Ta sẽ tô màu xanh cho đúng $1964$ giao điểm trong số đó thì rõ ràng mỗi đường tròn đơn vị tâm xanh sẽ đi qua đúng hai điểm đỏ. Mô hình này thỏa đề bài.

Vậy số điểm xanh lớn nhất là $1964$.

---

**Bài toán 3.** *Mỗi số từ $1$ đến $25$ được tô xanh hoặc đỏ. Tìm các cách tô màu thỏa mãn đồng thời các điều kiện sau:*
- *i) Số $5$ tô màu đỏ.*
- *ii) Nếu hai số $x, y$ khác màu và $x + y \le 25$ thì số $x + y$ được tô màu xanh.*
- *iii) Nếu hai số $x, y$ khác màu và $xy \le 25$ thì số $xy$ được tô màu đỏ.*

**Phân tích.** Cần tô màu $25$ số thỏa mãn cả $3$ yêu cầu đặt ra, do iii) nên ta xét bài toán ở hai trường hợp, số $1$ màu đỏ và số $1$ màu xanh. Bài toán này đòi hỏi tính toán chi tiết và suy luận lôgic.

**Lời giải.**
- **TH1:** Số $1$ được tô màu đỏ.
  Giả sử tồn tại $k \in \{2, 3, 4, \dots, 25\}$ được tô màu xanh thì $1$ và $k$ khác màu và tích $1 \cdot k \le 25$ nên $k$ được tô màu đỏ, vô lý. Vậy tất cả các số từ $1$ đến $25$ được tô màu đỏ.
- **TH2:** Số $1$ được tô màu xanh.
  Theo i) thì số $5$ được tô màu đỏ và do $5 = 4 + 1$ nên số $4$ xanh. Vì $5 = 2 + 3$ đỏ nên số $2$ và số $3$ được tô cùng màu. Nếu $2$ và $3$ cùng màu đỏ thì $3 = 2 + 1$ được tô xanh, vô lý. Vậy $2$ và $3$ đều được tô màu xanh.
  Các số còn lại được tô như sau:

| Biểu diễn | Màu | Biểu diễn | Màu |
|:---:|:---:|:---:|:---:|
| $6 = 5 + 1$ | Xanh | $16 = 15 + 1$ | Xanh |
| $7 = 5 + 2$ | Xanh | $17 = 15 + 2$ | Xanh |
| $8 = 5 + 3$ | Xanh | $18 = 15 + 3$ | Xanh |
| $9 = 5 + 4$ | Xanh | $19 = 15 + 4$ | Xanh |
| $10 = 5 \cdot 2$ | Đỏ | $20 = 2 \cdot 10$ | Đỏ |
| $11 = 5 + 6$ | Xanh | $21 = 20 + 1$ | Xanh |
| $12 = 5 + 7$ | Xanh | $22 = 20 + 2$ | Xanh |
| $13 = 5 + 8$ | Xanh | $23 = 20 + 3$ | Xanh |
| $14 = 5 + 9$ | Xanh | $24 = 20 + 4$ | Xanh |
| $15 = 5 \cdot 3$ | Đỏ | $25 = 1 \cdot 25$ | Xanh |
| | | $25 = 10 + 15$ | Đỏ |

Tóm lại có $3$ cách tô màu các số từ $1$ đến $25$ như sau:
- **Cách 1:** Tô tất cả $25$ số này cùng là màu đỏ.
- **Cách 2:** Tô các số $1, 2, 3, 4, 6, 7, 8, 9, 11, 12, 13, 14, 16, 17, 18, 19, 21, 22, 23, 24, 25$ màu xanh; các số $5, 10, 15, 20$ màu đỏ.
- **Cách 3:** Tô các số $1, 2, 3, 4, 6, 7, 8, 9, 11, 12, 13, 14, 16, 17, 18, 19, 21, 22, 23, 24$ màu xanh; các số $5, 10, 15, 20, 25$ màu đỏ.

Xin giới thiệu bài toán 3.1 với mô hình $15$ số nguyên dương đầu tiên để bạn đọc nghiên cứu.

**Bài toán 3.1.** *Mỗi số từ $1$ đến $15$ được tô xanh hoặc đỏ. Tìm các cách tô màu thỏa mãn đồng thời các điều kiện sau:*
- *i) Số $15$ tô màu đỏ.*
- *ii) Nếu $x, y$ khác màu và $x + y \le 15$ thì số $x + y$ được tô màu xanh.*
- *iii) Nếu $x, y$ khác màu và $xy \le 15$ thì số $xy$ được tô màu đỏ.*

---

**Bài toán 4.** *Cho $n$ là một số nguyên dương chẵn, $n \ge 4$. Ta tô màu mỗi số trong các số nguyên dương từ $1$ đến $n$ sao cho $\frac{n}{2}$ số trong chúng được tô màu xanh và $\frac{n}{2}$ số còn lại được tô màu đỏ. Với mỗi cách tô như vậy, kí hiệu $f_n$ là số các số nguyên dương bất kì mà nó có thể viết được dưới dạng tổng hai số khác màu.*
- *a) Tìm tất cả các giá trị của $f_4$.*
- *b) Khi $n \ge 8$, chứng minh rằng $f_n < 2n - 3$. Hãy chỉ ra một cách tô màu thỏa mãn $f_n = 2n - 5$.*

**Phân tích.** Với $4$ số nguyên dương đầu tiên, thực hiện tô màu lần lượt các số, ta tính được $f_4 = 3,\; f_4 = 4$.

Với $n \ge 8$. Các số viết được thành tổng của hai số khác màu sẽ nhận giá trị từ số nhỏ nhất là $1 + 2 = 3$ đến số lớn nhất là $(n - 1) + n = 2n - 1$. Do đó $f_n \le 2n - 3$.

Bước đánh giá này cơ bản nhưng rất quan trọng, chỉ cần xét trường hợp dấu "$=$" có xảy ra hay không là ta có thể giải quyết được yêu cầu bài toán. Rõ ràng ở đây, dấu "$=$" không xảy ra (chứng minh bằng phản chứng). Vậy cần chỉ ra một cách tô màu thỏa mãn $f_n = 2n - 5$.

**Lời giải.**
a) Không mất tính tổng quát, ta giả sử số $1$ được tô màu xanh. Ta có các trường hợp sau:
- 1X, 2X, suy ra 3Đ, 4Đ; các số viết được thành tổng hai số khác màu là $4, 5, 6$; hay $f_4 = 3$.
- 1X, 2Đ, 3X, suy ra 4Đ; các số viết được thành tổng hai số khác màu là $3, 5, 7$; hay $f_4 = 3$.
- 1X, 2Đ, 3Đ, suy ra 4X; các số viết được thành tổng hai số khác màu là $3, 4, 6, 7$; hay $f_4 = 4$.

Vậy $f_4 \in \{3; 4\}$.

b)
- Với $n \ge 8$. Các số viết được thành tổng của hai số khác màu sẽ nhận giá trị từ số nhỏ nhất là $1 + 2 = 3$ đến số lớn nhất là $(n - 1) + n = 2n - 1$, do đó $f_n \le 2n - 3$.
  Nếu $f_n = 2n - 3$ thì tất cả các số từ $3$ đến $n - 1$ đều được viết thành tổng của hai số khác màu. Ta có thể coi 1X, 2Đ. Vì các số $4$ đến $n - 1$ cũng được viết thành tổng của hai số khác màu cho nên 3Đ, 4Đ, $\dots$, $(n - 2)$Đ.
  Lúc này, có tất cả $n - 3$ số được tô màu đỏ, nhưng $n - 3 - \frac{n}{2} = \frac{n}{2} - 3 > 0$ với mỗi $n$ chẵn, $n \ge 8$, hay nói khác, số số được tô màu Đ lớn hơn $\frac{n}{2}$. Điều này trái với giả thiết của bài toán. Do đó $f_n < 2n - 3$.
- Ta chỉ ra cách để tô màu thỏa mãn $f_n = 2n - 5$: Giả sử $n = 2k$, ta tô X tất cả $k$ số $1, 2, 4, 6, \dots, 2k - 2$ và tô Đ $k$ số còn lại là $3, 5, 7, \dots, 2k - 1, 2k$ thì tất cả các số được viết thành tổng của hai số khác màu là $4, 5, 6, 7, \dots, 4k - 2$, có tất cả $(4k - 2) - 4 + 1 = 4k - 5 = 2n - 5$ số. Bài toán được thỏa mãn.

**Bình luận.** Có thể thay đổi cách đặt câu hỏi b, chẳng hạn như *"Tìm giá trị lớn nhất của $f_n$"*. Cách hỏi này xem như rút câu dẫn, nâng mức độ của bài toán lên, phù hợp với nhóm học sinh giỏi đã thành thạo dạng cực trị tổ hợp.

---

**Bài toán 5.** *Cho đa giác đều $(H)$ có $2017$ đỉnh mà mỗi đỉnh được tô bởi một trong ba màu: xanh, đỏ, vàng với số lượng lần lượt là $a, b, c$ sao cho các số $a, b, c$ đều lẻ. Gọi $x, y, z$ lần lượt là số tam giác cân có ba đỉnh thuộc $(H)$ mà các đỉnh của mỗi tam giác được tô bởi: một màu, hai màu, ba màu.*
- *a) Chứng minh rằng $3x + y = 3(C_a^2 + C_b^2 + C_c^2)$.*
- *b) Chứng minh rằng $z > 0$.*

**Phân tích.** Nhận xét hai đỉnh bất kỳ thì có đúng $3$ cách chọn một đỉnh thứ ba để được một tam giác cân, ta đếm các bộ $(M, N, P)$ với đỉnh $M, N$ không tính thứ tự, tô cùng màu và nằm trong tam giác cân tại $P$ bằng hai cách: đếm theo màu và đếm theo loại đỉnh. Để chứng minh $z > 0$, ta dùng phản chứng giả sử $z = 0$, khi đó $x + y = C_{2017}^2$, kết hợp với câu a để dẫn đến mâu thuẫn.

**Lời giải.**
a) Nhận xét, với hai đỉnh tùy ý trong $2017$ đỉnh của đa giác $(H)$ thì có đúng $3$ cách chọn một đỉnh thứ $3$ để được một tam giác cân.

Thật vậy, giả sử có hai đỉnh $A, B$ và cung nhỏ $AB$ chứa trong đó $k$ điểm. Trước hết, vì $2017$ lẻ nên trên cung lớn hoặc trên cung nhỏ $AB$ sẽ có đúng một điểm $C$ cách đều $A, B$. Ngoài ra, đường tròn $(A, AB)$ và $(B, BA)$ cắt $(H)$ tại các điểm $D, E$ cũng thỏa mãn yêu cầu.

Chú ý rằng $(2017, 3) = 1$ nên không có tam giác đều nào trong các đỉnh của $(H)$, suy ra các điểm $C, D, E$ là duy nhất.

Từ đó, ta đếm các bộ $(M, N, P)$ với đỉnh $M, N$ không tính thứ tự, tô cùng màu và nằm trong tam giác cân tạo bởi $M, N, P$:
- **Đếm theo màu:** Chọn hai đỉnh $M, N$ cùng màu, có $C_a^2 + C_b^2 + C_c^2$ cách. Chọn tam giác cân chứa hai điểm đó có thêm $3$ cách; nên số bộ trên là $3(C_a^2 + C_b^2 + C_c^2)$.
- **Đếm theo loại đỉnh:** Tam giác loại $x, y, z$ cho tương ứng $3, 1, 0$ cặp đỉnh cùng màu, nên có $(3x + y)$ bộ.

So sánh kết quả ở hai cách đếm, ta được $3x + y = 3(C_a^2 + C_b^2 + C_c^2)$.

b) Giả sử $z = 0$. Ta thấy mỗi cách chọn $2$ điểm bất kì từ $2017$ điểm sẽ xác định được một tam giác cân loại $x$ hoặc loại $y$ (tổng số tam giác cân của $(H)$ là $C_{2017}^2$, vì mỗi tam giác cân có đúng một đỉnh cân nên tương ứng $1$–$1$ với cạnh đáy). Do đó số tam giác cân loại $x$ hoặc loại $y$ là $x + y = C_{2017}^2$.

Từ đẳng thức đã chứng minh ở câu a, ta có:
$$\begin{aligned}
3x + y &= 3(C_a^2 + C_b^2 + C_c^2) \\
\Leftrightarrow 3x + y &= 3\left(\frac{a(a - 1)}{2} + \frac{b(b - 1)}{2} + \frac{c(c - 1)}{2}\right) \\
\Leftrightarrow 3(x + y) - 2y &= \frac{3}{2}(a^2 + b^2 + c^2 - a - b - c) \\
\Leftrightarrow 3C_{2017}^2 - 2y &= \frac{3}{2}(a^2 + b^2 + c^2 - 2017) \quad (\text{do } a + b + c = 2017) \\
\Leftrightarrow 3 \cdot \frac{2017 \cdot 2016}{2} - 2y &= \frac{3}{2}(a^2 + b^2 + c^2 - 2017) \\
\Leftrightarrow 3 \cdot 2017 \cdot 2016 - 4y &= 3(a^2 + b^2 + c^2 - 2017) \\
\Leftrightarrow 3 \cdot 2017 \cdot 2017 - 4y &= 3(a^2 + b^2 + c^2) \\
\Leftrightarrow 3 \cdot 2017^2 &\equiv 3(a^2 + b^2 + c^2) \pmod 4.
\end{aligned}$$

Tuy nhiên $a, b, c$ đều lẻ nên $3(a^2 + b^2 + c^2) \equiv 1 \pmod 4$, còn $3 \cdot 2017^2 \equiv 3 \pmod 4$, mâu thuẫn với kết luận trên. Điều này chứng tỏ $z > 0$.

**Bình luận.** Bài toán 5 trích từ bài gốc của đề IMO Shortlist 2016. Việc chia thành hai ý a) và b) giúp học sinh có bước đệm ("cầu dẫn") để tiếp cận chứng minh.

---

Trên đây là một số bài toán có sự phân tích và hướng dẫn cách tiếp cận từ giáo viên. Phần tiếp theo của chuyên đề là các bài toán tô màu điểm có lời giải để bạn đọc tham khảo thêm.

**Bài toán 6.** *Trên mặt phẳng, cho một số điểm màu đỏ và một số điểm màu xanh. Người ta nối các điểm khác màu lại với nhau sao cho mỗi điểm xanh được nối với một hoặc hai điểm đỏ, ngược lại mỗi điểm đỏ được nối với ít nhất một điểm xanh. Chứng minh rằng ta có thể xóa đi không quá một nửa số điểm (trong số các điểm đã cho) sao cho với các điểm còn lại, mỗi điểm màu xanh được nối với đúng một điểm màu đỏ.*

**Lời giải.** Giả sử $m, n$ tương ứng là số điểm màu xanh và số điểm màu đỏ đã cho ($m, n$ là các số nguyên dương). Ta gọi một điểm màu xanh là điểm xanh loại $1$ nếu nó được nối với một điểm màu đỏ, và gọi một điểm màu xanh là điểm xanh loại $2$ nếu nó được nối với hai điểm màu đỏ. Giả sử có $x$ điểm xanh loại $1$ và $y$ điểm xanh loại $2$, thì $x, y \in \mathbb{N}$ và $x + y = m$. Đặt $k = \left\lfloor \frac{n}{2} \right\rfloor$.

Ta gọi một phương án xóa điểm là phương án tốt nếu các điểm còn lại, mỗi điểm màu xanh được nối với đúng một điểm màu đỏ và trong các điểm bị xóa có đúng $k$ điểm đỏ.
- Xét phương án xóa điểm như sau: xóa $k$ điểm màu đỏ tùy ý và xóa các điểm xanh gồm:
  - Tất cả các điểm xanh loại $1$ mà mỗi điểm đều được nối với điểm đỏ trong số $k$ điểm đã bị xóa.
  - Tất cả các điểm xanh loại $2$ mà mỗi điểm đều không nối với điểm màu đỏ nào trong số $k$ điểm đã bị xóa (hoặc nối với cả hai điểm đỏ trong số $k$ điểm đã bị xóa).
  Dễ thấy, phương án xóa điểm nêu trên là một phương án tốt.
- Ngược lại, trong mỗi phương án xóa tốt, cùng với $k$ điểm màu đỏ đã bị xóa ta phải xóa tất cả các điểm màu xanh có tính chất như mô tả ở trên. Từ đó suy ra có tất cả $C_n^k$ phương án tốt và:
  - Mỗi điểm màu xanh loại $1$ sẽ bị xóa trong $C_{n-1}^{k-1}$ phương án.
  - Mỗi điểm màu xanh loại $2$ sẽ bị xóa trong $(C_{n-2}^{k-2} + C_{n-2}^k)$ phương án.

Do đó, tổng số điểm xanh (kể cả lặp) bị xóa trong tất cả $C_n^k$ phương án tốt là:
$$S = x C_{n-1}^{k-1} + y\left(C_{n-2}^{k-2} + C_{n-2}^k\right).$$

Theo nguyên lý Dirichlet, suy ra tồn tại một phương án tốt mà trong đó số điểm xanh bị xóa không vượt quá $t = \frac{S}{C_n^k}$.

Mặt khác $C_{n-1}^{k-1} \le \frac{1}{2} C_n^k$ và $C_{n-2}^{k-2} + C_{n-2}^k \le \frac{1}{2} C_n^k$, ta có $t \le \frac{x + y}{2} = \frac{m}{2}$, kết hợp điều này với cách đặt $k = \left\lfloor \frac{n}{2} \right\rfloor$ ta được $t + k \le \frac{m + n}{2}$, nghĩa là phương án tốt này thỏa mãn điều kiện đề bài.

---

**Bài toán 7.** *Xét số nguyên dương $n > 1$, người ta muốn tô tất cả các số tự nhiên bởi một trong hai màu: xanh hoặc đỏ sao cho các điều kiện sau đồng thời thỏa mãn:*
- *i) Mỗi số tô một màu, mỗi màu tô vô số số.*
- *ii) Tổng của $n$ số đôi một khác nhau được tô cùng màu là một số cùng màu.*

*Có thể thực hiện phép tô màu nói trên hay không, nếu: a) $n = 2012$? b) $n = 2013$?*

**Lời giải.**
a) Giả sử tô được với $n = 2012$ thỏa mãn yêu cầu. Vì mỗi màu tô vô hạn số nên sẽ tồn tại một số $a_1$ tô màu xanh và $b_1 = a_1 + 1$ tô màu đỏ; tồn tại số $b_2$ tô màu đỏ và $a_2 = b_2 + 1$ tô màu xanh; $\dots$; tương tự cũng có số $b_{2012}$ tô màu đỏ và $a_{2012} = b_{2012} + 1$ tô màu xanh (với các cặp đôi một rời nhau). Từ đây ta có số $A = \sum_{i=1}^{2012} a_i$ được tô màu xanh và số $B = \sum_{i=1}^{2012} b_i$ được tô màu đỏ $(*)$. Tuy nhiên với cách chọn trên thì $A = B$, điều này mâu thuẫn với $(*)$. Do đó không thể thực hiện cách tô màu theo yêu cầu khi $n = 2012$.

b) Với $n = 2013$ ta sẽ tô màu như sau: Các số chẵn tô màu xanh, các số lẻ tô màu đỏ. Khi đó tổng của $2013$ số chẵn là số chẵn (màu xanh), tổng của $2013$ số lẻ là một số lẻ (màu đỏ). Vậy khi $n = 2013$ thì thực hiện được phép tô màu.

**Bình luận.** Bài toán 7 giới thiệu hai mô hình cụ thể với $2012$ và $2013$ số. Ta có thể đặt câu hỏi tổng quát hơn với $n$ chẵn và $n$ lẻ.

---

**Bài toán 8.** *Tập hợp các số nguyên dương được tô bởi hai màu: đen hoặc trắng. Giả sử rằng tổng của hai số khác màu luôn được tô đen và có vô hạn số tô màu trắng. Gọi $a$ là một số nguyên dương được tô trắng, hỏi số $a^{2015} - a$ được tô màu gì?*

**Lời giải.** Do tập $\mathbb{N}^*$ vô hạn và bị chặn dưới, lại có vô hạn số tô màu trắng nên tồn tại số nguyên dương bé nhất màu trắng, gọi là số $p$ $(*)$. Ta chứng minh một số nguyên dương được tô màu trắng khi và chỉ khi nó là bội của $p$.
- Trước tiên ta chứng minh một số màu trắng thì chia hết cho $p$. Giả sử tồn tại số $k$ màu trắng, $k$ không chia hết cho $p$. Ta viết $k = lp + r,\; l \in \mathbb{N}^*,\; 0 < r < p$.
  Ta có $p < k$ và $k = p + (k - p)$, $k, p$ màu trắng nên $k - p$ cũng màu trắng. Như vậy với $k - p = (k - 2p) + p$ ta cũng được $k - 2p$ màu trắng. Tiếp tục quy trình trên ta thu được $k - lp = r$ màu trắng với $r < p$, mâu thuẫn với giả thiết cực hạn ở $(*)$. Vậy $k$ chia hết cho $p$.
- Bây giờ, ta giả sử tồn tại một số chia hết cho $p$ mà được tô màu đen. Ta gọi đó là số $m = pq,\; q \in \mathbb{N}^*$, tức là $m$ màu đen, $p$ màu trắng. Khi đó $m + p = pq + p = p(q + 1)$ màu đen. Suy ra $p(q + 1) + p = p(q + 2)$ màu đen, $\dots$ Tiếp tục quy trình như vậy ta sẽ thu được mọi số $k \ge m$ chia hết cho $p$ thì $k$ được tô màu đen, nên chỉ có hữu hạn số màu trắng (vì mọi số màu trắng đều chia hết cho $p$), mâu thuẫn với giả thiết có vô hạn số màu trắng. Vậy một số có màu trắng khi và chỉ khi nó là bội của $p$.

Ta có số $a$ được tô màu trắng nên $a \vdots p$. Do đó $(a^{2015} - a) \vdots p$ hay $a^{2015} - a$ được tô màu trắng.

**Bình luận.** Mấu chốt của bài toán 8 là chứng minh được *"Một số có màu trắng khi và chỉ khi nó là bội của $p$"*, dùng được cả chiều thuận và chiều đảo.

---

**Bài toán 9.** *Tìm số nguyên dương $n$ bé nhất ($n > 2$) thỏa mãn tính chất sau: Mọi cách tô hai màu (mỗi điểm tô một màu) cho $n$ điểm khác nhau $A_1, A_2, \dots, A_n$ trên một đường thẳng với $A_1A_2 = A_2A_3 = \dots = A_{n-1}A_n$, luôn tồn tại ba điểm là $A_i, A_j, A_{2j-i}$ ($1 \le i < j < 2j - i \le n$) có cùng một màu.*

**Lời giải.** Ta phát biểu lại bài toán như sau: *Mỗi số nguyên từ $1$ đến $n \ge 3$ được tô bởi một trong hai màu: xanh hoặc đỏ. Tìm số nguyên dương $n$ nhỏ nhất để với mọi cách tô màu, đều tồn tại ba số cùng màu lập thành cấp số cộng.*

Với $n \le 8$ ta có thể tô $1, 2, 5, 6$ màu xanh và $3, 4, 7, 8$ màu đỏ thì không có ba số nào cùng màu mà lập thành cấp số cộng.

Giả sử với $n = 9$ ta có cách tô màu các số $1, 2, 3, 4, 5, 6, 7, 8, 9$ để không có ba số nào cùng màu lập thành cấp số cộng. Giả sử số $5$ được tô màu xanh. Ta xét các số $4$ và $6$ như sau:
- **TH1:** $4$ và $6$ cùng màu, dĩ nhiên phải là cùng màu đỏ, thì $2$ và $8$ phải xanh. Khi đó $2, 5, 8$ là một cấp số cộng mà lại được tô cùng màu xanh, trái với giả thiết phản chứng.
- **TH2:** $4$ và $6$ khác màu, do tính đối xứng nên ta giả sử $4$ màu xanh và $6$ màu đỏ.
  - Vì $4$ và $5$ màu xanh nên $3$ màu đỏ.
  - Vì $3$ và $6$ màu đỏ nên $9$ màu xanh.
  - Vì $5$ và $9$ màu xanh nên $1$ màu đỏ và $7$ màu đỏ.
  - Vì $6$ và $7$ màu đỏ nên $8$ màu xanh.
  - Vì $5$ và $8$ màu xanh nên $2$ màu đỏ.
  Khi đó $1, 2, 3$ là một cấp số cộng mà lại được tô cùng màu đỏ, trái với giả thiết phản chứng.

Vậy $n = 9$ là số nguyên dương nhỏ nhất thỏa mãn đề bài.

**Bình luận.** Việc chuyển giả thiết hình học thành *"bộ ba số cùng màu lập thành cấp số cộng"* đưa bài toán về cực trị tổ hợp quen thuộc (số Van der Waerden $W(2, 3) = 9$).

---

**Bài toán 10.** *Tìm số nguyên dương $k$ bé nhất sao cho ta có thể tô màu các số nguyên dương từ $1$ đến $2011$ bằng $k$ màu khác nhau để không có hai số nào cùng màu là bội của nhau.*

**Lời giải.** Ta thấy các số $2^0, 2^1, 2^2, \dots, 2^{10}$ không thể nào cùng màu, cho nên số màu cần dùng là $k \ge 11$.

Với $k = 11$ ta phân hoạch tập hợp các số nguyên dương từ $1$ đến $2011$ thành $11$ tập hợp như sau:
$$A_i = \{2^i, 2^i + 1, \dots, 2^{i+1} - 1\},\quad i = 0, 1, 2, \dots, 9, \qquad \text{và} \qquad A_{10} = \{2^{10}, 2^{10} + 1, \dots, 2011\}.$$
(Cụ thể $A_0 = \{2^0\},\; A_1 = \{2^1, 3\},\; A_2 = \{2^2, 5, 6, 7\}, \dots$).

Rõ ràng trong từng tập hợp như vậy, không có hai số nào là bội của nhau. Đến đây ta dùng màu thứ $i + 1$ để tô cho các số thuộc tập $A_i$ thì phép tô này thỏa mãn đề bài và $11$ màu là số ít nhất ta cần tìm.

**Bình luận.** Cách giải không thay đổi khi ta thay $2011$ bằng một số nguyên dương bất kì.

---

### Bài tập dành cho bạn đọc (có hướng dẫn và gợi ý giải)

**Bài toán 1.** *Người ta tô màu tất cả các số nguyên dương bằng hai màu trắng và đen. Biết rằng tổng của hai số khác màu là một số được tô đen và có vô hạn các số được tô màu trắng. Gọi số nguyên dương nhỏ nhất lớn hơn $1$ được tô đen là $q$. Chứng minh rằng $q$ là số nguyên tố.*

**Lời giải.** Giả sử số $1$ được tô màu trắng. Nếu $q$ là số được tô màu đen thì $q + 1$ được tô màu đen, suy ra $q + 2 = (q + 1) + 1$ được tô màu đen. Cứ tiếp tục như vậy thì mọi số $n > q$ đều được tô màu đen. Do đó chỉ có hữu hạn số được tô màu trắng, mâu thuẫn giả thiết. Vậy số $1$ được tô màu đen.

Nếu $q = 2$ hoặc $q = 3$ thì ta có $q$ là số nguyên tố. Nếu $q > 3$, khi đó $1 < q - 2 < q$ do đó $q - 2$ được tô màu trắng nên $(q - 2) + 1 = q - 1$ được tô màu đen, mâu thuẫn vì $q - 1 < q$. Vậy $q = 2$ hoặc $q = 3$.

---

**Bài toán 2 [Ả Rập, 2015].** *Mười đỉnh của đa giác đều $20$ cạnh $A_1 A_2 \dots A_{20}$ được tô đen và các đỉnh còn lại được tô trắng. Xét tập $S$ bao gồm đường chéo $A_1 A_4$ và tất cả các đường chéo có cùng độ dài với nó. Chứng minh rằng trong $S$, số đường chéo có hai đầu mút cùng màu đen bằng với số đường chéo có hai đầu mút cùng màu trắng. Từ đó tìm tất cả các giá trị có thể có của số đường chéo có hai đầu mút cùng màu đen trong tập $S$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/figures/fig-08-1.svg' | relative_url }}" alt="Đa giác đều 20 cạnh với tập hợp đường chéo có độ dài bằng A1A4">
</figure>

Kí hiệu như hình vẽ, vì $\gcd(20, 3) = 1$ nên các đường chéo thuộc $S$ có thể tạo thành một dây đi qua hết tất cả các đỉnh của đa giác đã cho.

Vì mỗi đỉnh được tô đen hoặc trắng nên ta có thể chia chúng thành các nhóm gồm các đỉnh đen liên tiếp và các đỉnh trắng liên tiếp.

Rõ ràng, một nhóm đen nằm giữa hai nhóm trắng và một nhóm trắng nằm giữa hai nhóm đen. Suy ra số lượng nhóm trắng và nhóm đen bằng nhau, đặt là $k$.

Trong một nhóm có kích thước là $a$ thì có số đường chéo là $a - 1$. Tổng số đường chéo trong nhóm trắng là $10 - k$, tổng số đường chéo có hai đầu mút màu trắng và tổng số đường chéo có hai đầu mút màu đen là bằng nhau và cùng bằng $10 - k$.

Do đó, số đường chéo cần tìm có thể nhận các giá trị là $0, 1, 2, \dots, 9$ (với $1 \le k \le 10$, hoặc nếu tính cả $10$ thì $k \ge 1$ nên $10 - k \in \{0, 1, \dots, 9\}$; bản in ghi $1, 2, 3, \dots, 10$).

---

**Bài toán 3 [Việt Nam, 2014].** *Cho đa giác đều $103$ cạnh. Tô màu đỏ $79$ đỉnh của đa giác và tô màu xanh các đỉnh còn lại. Gọi $A$ là số cặp đỉnh đỏ kề nhau và $B$ là số cặp đỉnh xanh kề nhau.*
- *a) Tìm tất cả các giá trị có thể nhận được của cặp $(A, B)$.*
- *b) Xác định số cách tô màu các đỉnh của đa giác để $B = 14$. Biết hai cách tô màu được xem là như nhau nếu chúng có thể nhận được nhau qua một phép quay quanh tâm của đường tròn ngoại tiếp đa giác.*

**Lời giải.**
a) Gọi $k$ là số dãy gồm các đỉnh liên tiếp được tô xanh và bị chặn hai đầu bởi đỉnh màu đỏ, và $h$ là số dãy gồm các đỉnh liên tiếp được tô đỏ và bị chặn hai đầu bởi đỉnh màu xanh. Dễ thấy giữa hai dãy đỏ là một dãy xanh và giữa hai dãy xanh là một dãy đỏ nên $k = h$.

Gọi $a_1, a_2, \dots, a_k$ là số lượng các đỉnh trong các dãy xanh, $b_1, b_2, \dots, b_k$ là số lượng các đỉnh trong các dãy đỏ thì $\sum_{i=1}^k b_i = 79$ và $\sum_{i=1}^k a_i = 103 - 79 = 24$.

Trong một dãy cùng màu có số lượng $t$ thì có $t - 1$ cặp đỉnh liên tiếp cùng màu. Suy ra $A = \sum_{i=1}^k (b_i - 1) = 79 - k$, tương tự $B = 24 - k$. Do đó các cặp $(A, B)$ có dạng $(79 - k, 24 - k)$ với $1 \le k \le 24$ (tác giả xét $0 \le k \le 24$ cho $25$ cặp).

b) Do $B = 14$ nên theo đẳng thức đã xây dựng ở trên thì $14 = 24 - k \Leftrightarrow k = 10$. Như thế, có tổng cộng $10$ dãy xanh và $10$ dãy đỏ. Số nghiệm nguyên dương của các phương trình $\sum_{i=1}^{10} a_i = 24$ và $\sum_{i=1}^{10} b_i = 79$ lần lượt là $C_{23}^9$ và $C_{78}^9$.

Do xếp trên một vòng tròn nên chỉ xét vị trí tương đối của nhóm với nhau chứ không xét vị trí cố định của từng nhóm. Vậy số cách tô màu thỏa mãn đề bài là $\frac{1}{10} C_{23}^9 \cdot C_{78}^9$.

---

**Bài toán 4.** *Giả sử $S$ là tập hợp hữu hạn các điểm mà mỗi điểm của nó được tô bởi một trong hai màu xanh hoặc đỏ. Gọi $A_1, A_2, \dots, A_{68}$ là các tập con của tập $S$ mà trong mỗi tập chứa đúng $5$ điểm thỏa mãn đồng thời:*
- *Mỗi tập trong $A_1, A_2, \dots, A_{68}$ chứa ít nhất một điểm đỏ.*
- *Với ba điểm bất kì trong $S$, tồn tại đúng một tập $A_i$ chứa cả ba điểm đó.*

*a) Tìm số phần tử của tập $S$.*
*b) Tồn tại hay không một tập con $A_i$ chứa đúng bốn hoặc năm điểm đỏ? Vì sao?*

**Lời giải.**
a) Đặt $n = |S|$ thì số tập con có ba phần tử của $S$ là $C_n^3$. Số tập con có ba phần tử của một tập $A_i$ là $C_5^3$. Suy ra tất cả các tập con ba phần tử của $68$ tập $A_1, A_2, \dots, A_{68}$ đã nêu là $68 \cdot C_5^3$. Theo nguyên lý đếm bằng hai cách, ta được:
$$C_n^3 = 68 \cdot C_5^3 \Leftrightarrow n = 17.$$

b) Giả sử ngược lại là không tồn tại tập $A_i$ nào chứa đúng bốn điểm đỏ và chứa đúng năm điểm đỏ. Tức là mỗi tập $A_i$ chỉ chứa tối đa ba điểm đỏ.

Gọi $B$ là họ các tập con có ba phần tử của $S$ mà tập con đó chứa đúng một điểm đỏ và hai điểm xanh, gọi là *tập đỏ*.
- Giả sử trong tập $S$ có $r$ điểm đỏ thì $|B| = C_r^1 \cdot C_{17-r}^2$.
- Mặt khác, với mọi bộ ba điểm đỏ thì có duy nhất một tập hợp $A_i$ chứa chúng, trong tập này có đúng hai điểm xanh nên số tập đỏ trong $A_i$ là $C_3^1 \cdot C_2^2 = 3$ tập. Số tập $A_i$ chứa một hoặc hai điểm đỏ là $68 - C_r^3$. Nếu tập $A_i$ chứa một điểm đỏ thì số tập đỏ trong $A_i$ là $C_1^1 \cdot C_4^2 = 6$, còn nếu tập $A_i$ chứa hai điểm đỏ thì số tập đỏ trong $A_i$ là $C_2^1 \cdot C_3^2 = 6$. Vậy số tập đỏ là $|B| = 3C_r^3 + (68 - C_r^3) \cdot 6$.

Theo nguyên lý đếm bằng hai cách, ta được:
$$C_r^1 \cdot C_{17-r}^2 = 3C_r^3 + (68 - C_r^3) \cdot 6 \Leftrightarrow r^3 - 18r^2 + 137r = 408.$$
Phương trình trên không có nghiệm nguyên nên điều giả sử là sai. Vậy luôn tồn tại một tập con $A_i$ chứa bốn hoặc năm điểm đỏ.

---

**Bài toán 5.** *Cho một đa giác $2016$ đỉnh cùng được tô màu xanh. Mỗi lần thao tác, cho phép chọn ra $k$ đỉnh liên tiếp và đổi màu tất cả các đỉnh này: đỏ thành xanh, xanh thành đỏ. Hỏi có thể đổi tất cả các đỉnh sang màu đỏ được không với $k = 4,\; k = 5$ hoặc $k = 64$?*

**Lời giải.**
- Với $k = 4$, câu trả lời là **có**. Vì $2016$ chia hết cho $4$, ta chỉ cần đổi màu các cụm rời nhau gồm $4$ đỉnh liên tiếp.
- Với $k = 5$, câu trả lời là **có**. Ta cần đổi màu tất cả các cụm gồm $5$ đỉnh liên tiếp, không nhất thiết rời nhau. Khi đó mỗi đỉnh thuộc về $5$ cụm nên được đổi màu $5$ lần, tức là sẽ chuyển từ xanh sang đỏ.
- Với $k = 64$, câu trả lời là **không**. Thật vậy, ta thấy rằng $\gcd(64, 2016) = 32$ nên ta chia các đỉnh của đa giác thành $32$ nhóm, mỗi nhóm gồm các đỉnh có chỉ số đồng dư với nhau theo môđun $32$. Khi đó, mỗi nhóm có $\frac{2016}{32} = 63$ đỉnh. Mỗi lần thao tác, trong mỗi nhóm có đúng $\frac{64}{32} = 2$ đỉnh được đổi màu và là số chẵn. Do đó, số đỉnh màu đỏ của nhóm luôn là số chẵn, không cùng tính chẵn lẻ với số lượng đỉnh của nhóm ban đầu là số lẻ ($63$). Vì vậy, không thể đổi màu tất cả các đỉnh sang đỏ được.

---

**Bài toán 6.** *Trên bảng có $n$ điểm đôi một (không có ba điểm nào thẳng hàng) nối với nhau bởi các đoạn thẳng. Mỗi đoạn thẳng được tô bởi một trong $n$ màu phân biệt. Với mỗi ba màu tùy ý, tồn tại ba điểm mà ba đoạn thẳng nối chúng được tô tương ứng ba màu đó. Hỏi giá trị của $n$ có thể là a) $n = 6$? b) $n = 7$?*

**Lời giải.**
a) Câu trả lời **phủ định**. Giả sử ngược lại rằng ta có thể tô màu thỏa mãn đề bài. Xét một màu trong chúng, giả sử là màu xanh. Mỗi cạnh là cạnh của $4$ tam giác có đỉnh trong số các điểm đã cho. Ngoài ra, có tất cả $C_5^2 = 10$ cặp hai đoạn thẳng khác màu xanh, và ứng với mỗi cặp như thế, cùng với cạnh màu xanh thì luôn có một tam giác nhận chúng làm ba cạnh. Suy ra phải có ít nhất $3$ cạnh màu xanh, vì nếu không thì số tam giác nhận cạnh xanh là cạnh của nó sẽ không quá $2 \cdot 4 = 8$, ít hơn $10$. Rõ ràng điều này cũng đúng với một màu tùy ý nên suy ra tổng số cạnh tạo thành ít nhất là $6 \cdot 3 = 18$, trong khi chỉ có $C_6^2 = 15$ cạnh. Điều mâu thuẫn này cho ta thấy không thể tô được mô hình thỏa mãn với $6$ màu phân biệt.

b) Câu trả lời **khẳng định**. Ta xét mô hình bên dưới đây với các điểm tạo thành đa giác đều $7$ đỉnh mà các cạnh, đường chéo song song với nhau sẽ được đánh cùng một số. Khi đó rõ ràng mỗi màu trong số các màu sẽ được dùng đúng $3$ lần.

Ta dùng màu số $1$ là màu tô $AB, CG, DF$; màu số $2$ là màu tô $BC, AD, GE$; $\dots$ theo chiều kim đồng hồ đến màu số $7$ là màu tô $AG, BF, CE$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/figures/fig-08-2.svg' | relative_url }}" alt="Đồ thị đầy đủ K7 trên thất giác đều ABCDEFG tô 7 màu theo các lớp cạnh song song">
</figure>

Ta xét các bộ ba khác màu và có chứa màu số $1$, đó là các bộ sau đây:

| Bộ ba màu | Bộ ba điểm | Bộ ba màu | Bộ ba điểm | Bộ ba màu | Bộ ba điểm |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 1, 2, 3 | $A, F, D$ | 1, 3, 4 | $C, D, F$ | 1, 4, 6 | $C, F, G$ |
| 1, 2, 4 | $B, C, G$ | 1, 3, 5 | $C, D, G$ | 1, 4, 7 | $A, B, G$ |
| 1, 2, 5 | $A, B, C$ | 1, 3, 6 | $A, B, E$ | 1, 5, 6 | $D, F, G$ |
| 1, 2, 6 | $A, B, D$ | 1, 3, 7 | $A, B, F$ | 1, 5, 7 | $C, D, G$ |
| 1, 2, 7 | $C, E, G$ | 1, 4, 5 | $D, E, F$ | 1, 6, 7 | $B, D, F$ |

Do vai trò của các đỉnh và các màu là như nhau nên ta khẳng định được mỗi một bộ ba màu khác nhau trong $7$ màu đã cho luôn tồn tại bộ ba điểm mà ba đoạn thẳng nối chúng được tô bởi ba màu đó.

**Bình luận.** Bài toán 6 không hỏi trực tiếp về cách tô màu điểm mà hỏi về cách tô màu đoạn thẳng, tuy nhiên phương pháp xử lý giả thiết rất gần gũi với chùm bài toán tô màu điểm, đóng vai trò bước chuyển tiếp sang đề tài *"Tô màu cạnh"*.

---

**Bài toán 7 [China 2016].** *Một điểm được gọi là điểm hữu tỉ nếu các tọa độ của nó đều là số hữu tỉ. Với mỗi số nguyên dương $n$ cho trước, chứng minh rằng có thể sử dụng $n$ màu, đánh số từ $1, 2, \dots, n$ để tô tất cả các điểm hữu tỉ sao cho hai điều kiện sau cùng thỏa mãn:*
- *Mỗi điểm được tô một màu.*
- *Trên một đoạn thẳng có $2$ đầu mút là các điểm hữu tỉ, với mỗi màu $i$ thì luôn tìm được một điểm hữu tỉ thuộc đoạn thẳng này và được tô màu $i$.*

**Gợi ý.** Đánh số các màu từ $0$ đến $n - 1$. Gốc tọa độ tô màu bất kỳ; còn các điểm hữu tỉ dạng $(x; y) \ne (0; 0)$, ta tô màu $i$ sao cho $i \equiv \min\{v_2(x), v_2(y)\} \pmod n$. Ở đây kí hiệu $k = v_2(n)$ là số mũ đúng của $2$ trong $n$ nếu $n$ chia hết cho $2^k$ nhưng không chia hết cho $2^{k+1}$; đồng thời nếu $x = \frac{a}{b}$ ($a, b \in \mathbb{Z}, b \ne 0$) thì $v_2(x) = v_2(a) - v_2(b)$.

Đặt hai điểm $P\left(\frac{x_1}{z_1}; \frac{y_1}{z_1}\right)$ và $Q\left(\frac{x_2}{z_2}; \frac{y_2}{z_2}\right)$ với $x_1, x_2, y_1, y_2, z_1, z_2$ là các số nguyên và $z_1 z_2 \ne 0$. Do $P, Q$ phân biệt nên một trong hai số $x_1 z_2 - x_2 z_1$, $y_1 z_2 - y_2 z_1$ phải khác $0$. Giả sử $r = v_2(x_1 z_2 - x_2 z_1) \le v_2(y_1 z_2 - y_2 z_1)$, đặt thêm $s = v_2(z_1 z_2)$. Với số $i$ cho trước, chọn số nguyên $k > r$ sao cho $r - k - s \equiv i \pmod n$ và với $t = 2^{-k}$, ta chỉ ra điểm $R = tP + (1 - t)Q$ được tô màu $i$.

---

**Bài toán 8.** *Một đa giác đều $9$ cạnh có các đỉnh được tô bởi một trong hai màu: xanh hoặc đỏ. Chứng minh rằng tồn tại hai tam giác có đỉnh là các đỉnh của đa giác đã cho và thỏa mãn hai điều kiện sau: có diện tích bằng nhau, và tất cả các đỉnh của hai tam giác đều được tô cùng một màu.*

**Gợi ý.** Sử dụng nguyên lý Dirichlet để chỉ ra có $5$ đỉnh được tô cùng màu, chúng tạo với nhau thành $C_5^3 = 10$ tam giác. Xét các phép quay góc $\frac{k \cdot 2\pi}{9},\; k = 1, 2, \dots, 9$ quanh tâm đường tròn ngoại tiếp đa giác thì $10$ tam giác trên sẽ cho ta $90$ tam giác tô cùng màu ở các vị trí khác nhau. Chú ý rằng $C_9^3 = 84 < 90$ nên sẽ tồn tại hai tam giác cùng màu là ảnh của nhau qua $1$ trong $9$ phép quay đã xét, tức là có cùng diện tích.

---

**Bài toán 9.** *Có $200$ điểm phân biệt trên một đoạn thẳng. Ta tô màu $100$ điểm đen và $100$ điểm đỏ một cách tùy ý sao cho điểm đầu tiên bên trái và điểm cuối cùng bên phải có màu đen. Chứng minh ta có thể xóa đi một vài điểm liên tiếp, nhưng không phải tất cả $200$ điểm, mà trong chúng số điểm đen và số điểm đỏ bằng nhau.*

**Gợi ý.** Theo hướng từ trái sang phải, ta đặt $S_k$ là hiệu số giữa số điểm đen và số điểm đỏ trong $k$ điểm đầu tiên. Ta có $S_1 = 1,\; S_{199} = -1$ (vì điểm cuối cùng màu đen nên trong $199$ điểm trước nó đã có $99$ điểm đen và $100$ điểm đỏ). Nhận xét, với mọi $k$, từ $k$ sang $k + 1$ thì hiệu số giữa số điểm đen và số điểm đỏ sẽ tăng $1$ hoặc giảm $1$. Do vậy, tồn tại $l \in \{2, 3, \dots, 198\}$ để $S_l = 0$. Khi đó trong $l$ điểm đầu tiên này, số điểm đen và số điểm đỏ bằng nhau.
