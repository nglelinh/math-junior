---
layout: thtt_article
title: "Giai thừa và tổ hợp"
slug: "02-giai-thua-va-to-hop"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "P. H."
issue: 105
month: "11–12"
year: 1978
magazine_pages: "4–5"
lang: vi
permalink: /thtt/105/02-giai-thua-va-to-hop/
---

Trong nhiều năm nay, các số giai thừa và tổ hợp được dùng đến trong một số bài toán đăng trên báo *Toán học và tuổi trẻ*, thường đó là các bài toán thi quốc tế. Những khái niệm về số giai thừa và số tổ hợp không được đề cập đến trong chương trình học ở nhiều trường phổ thông, vì vậy khi gặp các số này nhiều bạn còn bỡ ngỡ. Bài này sẽ giúp các bạn làm quen với các khái niệm đó, thông qua một vài ví dụ thực tế; sau đó nêu thêm vài ứng dụng của tổ hợp.

1. Giả sử có $8$ học sinh giỏi toán ngang tài nhau. Có $8$ món quà có giá trị khác nhau để tặng cho $8$ bạn học sinh đó. Vì vậy phải tổ chức một cuộc thi nhất thời để sắp xếp thứ tự $8$ học sinh. Hỏi có tất cả bao nhiêu khả năng có thể xảy ra trong việc sắp xếp thứ tự này? (Ta giả thiết rằng bao giờ cũng có thể đánh giá được kết quả hơn kém trong các bài làm).

Rõ ràng nếu chỉ có hai bạn $A$ và $B$ thi với nhau thì có hai khả năng sắp xếp: $AB$ và $BA$. (Ký hiệu $AB$ chỉ $A$ xếp trên $B$).

Nếu có thêm bạn $C$ dự thi thì $C$ có thể thứ nhất, có thể thứ hai, có thể thứ ba; còn đối với $A$ và $B$ vẫn có hai khả năng: hoặc $A$ trên $B$, hoặc $B$ trên $A$. Vì vậy có tất cả $2 \times 3 = 6$ khả năng có thể xảy ra:

$$CAB,\quad CBA,\quad ACB,\quad BCA,\quad ABC,\quad BAC.$$

Nếu thêm bạn $D$ dự thi thì $D$ lại có thể được sắp xếp ở một trong bốn vị trí: thứ nhất, thứ hai, thứ ba, thứ tư. Khi đó có tất cả $2 \times 3 \times 4 = 24$ khả năng sắp xếp thứ tự bốn bạn $A, B, C, D$.

Tiếp tục suy luận như vậy, ta tìm được tất cả có $2 \times 3 \times 4 \times 5 \times 6 \times 7 \times 8 = 40320$ khả năng có thể xảy ra trong việc sắp xếp thứ tự $8$ học sinh.

Tổng quát, nếu có $n$ học sinh dự thi thì có tất cả $2 \times 3 \times 4 \times \dots \times n$ khả năng sắp xếp thứ tự.

Để cho gọn ta ký hiệu $2 \times 3 \times 4 \times \dots \times n = n!$ và đọc là «$n$ giai thừa».

Như vậy $n!$ là tích của $n$ số tự nhiên đầu tiên (thêm số $1$ cho đẹp):

$$n! = 1 \cdot 2 \cdot 3 \dots n.$$

Ở ví dụ trên, số khả năng sắp xếp thứ tự $8$ học sinh bằng $8!$.

2. Bây giờ giả sử chỉ có ba giải thưởng và các giải thưởng này có giá trị như nhau để tặng cho $8$ học sinh dự thi nói trên. Như vậy mục đích của cuộc thi là phân chia $8$ học sinh thành hai tập hợp con: tập hợp được giải gồm $3$ học sinh và tập hợp không được giải gồm $5$ học sinh. Ta tính xem có thể xảy ra bao nhiêu cách phân chia.

Để ý rằng nếu thứ tự các học sinh ở trong cùng một tập hợp con thay đổi thì cũng không tạo ra cách phân chia mới, vì vậy số khả năng phân chia giảm đi $3!\,5!$ lần so với số khả năng sắp xếp thứ tự $8$ học sinh, số đó bằng

$$8! : (3!\,5!).$$

Ta cũng có thể nói đó là số cách chọn $3$ học sinh trong số $8$ học sinh và gọi số đó là «tổ hợp chập $3$ của $8$». Tổ hợp chập $3$ của $8$ được ký hiệu là $C_8^3$ (cũng có khi dùng ký hiệu $\binom{8}{3}$).

Tổng quát: «tổ hợp chập $k$ của $n$» là

$$C_n^k = \frac{n!}{k!\,(n - k)!}.$$

Hiển nhiên là $C_n^{n-k} = C_n^k$. Vì $C_n^n = 1$ nên ta qui ước $C_n^0 = 1$.

Xin đưa ra dưới đây một số bài toán có dùng đến tổ hợp.

1) Có $15$ đội bóng thi đấu vòng tròn, mỗi đội đều đấu với mỗi đội khác một trận thì có tất cả bao nhiêu trận đấu?

Thực chất của bài toán là tính xem có bao nhiêu cách chọn hai đội trong số $15$ đội. Rõ ràng số cách chọn tức là số trận đấu bằng:

$$C_{15}^2 = 15! : (2!\,13!) = 14 \cdot 15 / 2 = 105.$$

2) Có nhiều nhất là bao nhiêu giao điểm các đường chéo trong một đa giác $n$ cạnh?

Ta thấy số giao điểm sẽ nhiều nhất nếu không có ba đường chéo nào đồng qui, ta tính số giao điểm trong trường hợp đó.

Ta nhận thấy rằng cứ $4$ đỉnh bất kỳ của đa giác thì xác định $1$ và chỉ một giao điểm các đường chéo. Vậy số giao điểm các đường chéo bằng $C_n^4$.

3. Tổ hợp có nhiều ứng dụng trong toán học. Ở đây xin nêu ra một ví dụ rất gần gũi đối với các bạn.

Các bạn đã được học các hằng đẳng thức:

$$\begin{aligned}
(a + b)^2 &= a^2 + 2ab + b^2, \\
(a + b)^3 &= a^3 + 3a^2b + 3ab^2 + b^3.
\end{aligned}$$

Dùng tổ hợp ta có thể viết

$$\begin{aligned}
(a + b)^2 &= C_2^0 a^2 + C_2^1 ab + C_2^2 b^2, \\
(a + b)^3 &= C_3^0 a^3 + C_3^1 a^2 b + C_3^2 a b^2 + C_3^3 b^3.
\end{aligned}$$

Các bạn hãy tự chứng minh công thức khai triển tổng quát:

$$(a + b)^n = C_n^0 a^n + C_n^1 a^{n-1} b + \dots + C_n^{n-1} a b^{n-1} + C_n^n b^n.$$

Công thức khai triển trên được gọi là **nhị thức Niu-tơn**.

Các bạn cũng đã biết các hệ số của các nhị thức Niu-tơn lập thành **tam giác Patxcan**:

$$\begin{array}{rcccccc}
 & 1 & & & & & \\
n = 1 & 1 & 1 & & & & \\
n = 2 & 1 & 2 & 1 & & & \\
n = 3 & 1 & 3 & 3 & 1 & & \\
n = 4 & 1 & 4 & 6 & 4 & 1 & \\
\cdots & \cdot & \cdot & \cdot & \cdot & \cdot & \cdot
\end{array}$$

Các số ở hai bên đều bằng $1$. Mỗi số ở trong bằng số ở trên nó cộng với số đằng trước số ở trên đó. Để giải thích được qui tắc này các bạn chỉ cần chứng minh công thức

$$C_{n+1}^{k+1} = C_n^{k+1} + C_n^k$$

và chú ý rằng $C_n^0 = 1,\; C_n^n = 1$.

Cuối cùng các bạn hãy thử áp dụng nhị thức Niu-tơn để giải bài toán sau:

*Bài toán.* Tìm ba chữ số cuối cùng của số $1979^{1964}$.
