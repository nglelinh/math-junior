---
layout: thtt_article
title: "Trò chơi «Cột và Dòng»"
slug: "07-tro-choi-cot-va-dong"
section: "Trò chơi toán học"
author: "Nguyễn Đình Tùng (Hà Nội)"
issue: 235
month: "01"
year: 1997
magazine_pages: "Bìa 3"
pages: "Bìa 3"
lang: vi
permalink: /thtt/235/07-tro-choi-cot-va-dong/
---

## I. Xuất xứ

Năm 1971 một trò chơi được phổ biến trong sinh viên khoa cơ toán trường Đại học Tổng hợp Mascơva. Trò chơi mang tên *"định thức"*, phát biểu như sau:

$2$ người chơi lần lượt viết vào bảng $3 \times 3$ các số nguyên dương nhỏ hơn $10$ (mỗi số dùng một lần). Khi bảng kín ta tính định thức $d$ của nó. Nếu $d > 0$ thì người đi trước thắng, nếu $d < 0$ thì người đi sau thắng.

Trò chơi này có một hình thức biến tướng đi hơi khác một chút:

$2$ người chơi lần lượt viết vào bảng $3 \times 3$ các số nguyên dương nhỏ hơn $10$ (mỗi số dùng một lần). Khi kín bảng, tính $2$ tổng: tổng $S_1$ các tích theo cột, tổng $S_2$ các tích theo dòng. Nếu $S_1 > S_2$ thì người đi trước thắng, nếu $S_1 < S_2$ thì người đi sau thắng.

Hai trò chơi này thực chất như nhau. Nhưng ta sẽ xét hình thức "cột và dòng" của trò chơi, về kĩ thuật thực hành đơn giản hơn và nó áp dụng được cho bất cứ ai chỉ cần biết cộng và nhân là đủ, mà không cần biết đến khái niệm định thức.

## II. Suy nghĩ có ích

Để giúp ích cho người chơi, ta hãy giải bài toán sau (xem Bảng 1):

| | | |
|---|---|---|
| $x_1$ | $x_2$ | $x_3$ |
| $x_4$ | $x_5$ | $x_6$ |
| $x_7$ | $x_8$ | $x_9$ |

*Bảng 1*

Tìm giá trị nhỏ nhất và giá trị lớn nhất của tổng:
$$S = x_1x_2x_3 + x_4x_5x_6 + x_7x_8x_9$$
($x_k$ — các số từ $1$ đến $9$).

Để tìm giá trị nhỏ nhất ta áp dụng vào $3$ số hạng của nó bất đẳng thức về trung bình cộng và trung bình nhân:
$$\frac{x_1x_2x_3 + x_4x_5x_6 + x_7x_8x_9}{3} \ge \sqrt[3]{x_1 \cdot x_2 \cdots x_9} = \sqrt[3]{9!} = \sqrt[3]{70 \cdot 72^2} > 71,$$
từ đó $S > 213$ và bởi vì $S$ nguyên, nên $S \ge 214$.

Nhưng $2 \cdot 5 \cdot 7 + 1 \cdot 8 \cdot 9 + 3 \cdot 4 \cdot 6 = 70 + 72 + 72 = 214$, nghĩa là giá trị nhỏ nhất cần tìm bằng $214$.

Để tìm giá trị lớn nhất ta áp dụng bổ đề sau:

*Nếu các số $a, b, c, d$ dương, $ab = cd$ và $|a - b| > |c - d|$ thì $a + b > c + d$.*

Ta lập tổng mới $S'$ như sau: số hạng cuối $x_7x_8x_9$ giữ nguyên không đổi, số hạng đầu $x'_1x'_2x'_3$ lập từ $3$ số nhỏ nhất của tập $\{x_1, x_2, \dots, x_6\}$, còn số hạng thứ hai lập từ $3$ số còn lại của tập trên.

Khi đó theo bổ đề $S \le S'$, đồng thời dấu đẳng thức sẽ xảy ra chỉ khi mỗi trong các số $x_1, x_2, x_3$ lớn hơn (hoặc nhỏ hơn) mỗi trong các số $x_4, x_5, x_6$. Từ đó ta được giá trị của tổng $S$ sẽ lớn nhất nếu tất cả các nhân tử của số hạng thứ nhất nhỏ hơn tất cả các nhân tử của số hạng thứ hai, đến lượt mình tất cả các nhân tử của số hạng thứ hai nhỏ hơn tất cả các nhân tử của số hạng thứ ba. Như vậy giá trị lớn nhất cần tìm bằng:
$$1 \cdot 2 \cdot 3 + 4 \cdot 5 \cdot 6 + 7 \cdot 8 \cdot 9 = 630.$$

**Tóm lại:** tổng $S$ nhận giá trị nhỏ nhất khi các số hạng của chúng gần nhau nhất (và do đó xấp xỉ bằng $71$), và sẽ nhận giá trị lớn nhất khi các số hạng của chúng khác nhau nhiều nhất. Từ đó có lời khuyên thực tế cho người chơi:

*Hướng sao cho các số hạng của đối phương xích gần nhau (và gần bằng $71$), còn các số hạng của mình thì khác xa nhau cực đại!*

Mặc dù lời khuyên này áp dụng chung cho cả $2$ đối thủ, nhưng dẫu sau người đi trước vẫn có nhiều ưu thế hơn do được chọn $5$ ô, trong khi người đi sau chỉ có $4$ ô. Ta hãy tìm hiểu kế hoạch của người đi trước.

## III. Chiến lược "71" của người đi trước

Giả sử bạn đi trước và sau nước đi đầu tiên, đối phương viết số vào cùng cột hoặc cùng dòng với số của bạn. Bây giờ bạn có thể áp dụng chiến lược "71" sau đây. Đối với mỗi dòng và mỗi cột đã viết kín, ta xác định số:
$$m = \begin{cases} P / 71 & \text{nếu } P \ge 72 \\ 71 / P & \text{nếu } P < 71, \end{cases}$$
ở đây $P$ là tích các số viết trong dòng hoặc cột đó.

Nước tiếp theo bạn phải bổ sung dòng hoặc cột theo nguyên tắc: nếu bổ sung DÒNG thì số cho giá trị $m$ đối với dòng đó đạt CỰC TIỂU CHO PHÉP (để tích có thể xấp xỉ $71$), còn nếu là CỘT thì số cho giá trị $m$ đối với cột đó đạt CỰC ĐẠI CHO PHÉP (để tích khác $71$ càng xa càng tốt).

| | | |
|---|---|---|
| | | |
| | $3$ | |
| | $5$ | |

*Bảng 2a*

| | | |
|---|---|---|
| | $1$ | |
| | $3$ | $4$ |
| | $5$ | |

*Bảng 2b*

Chẳng hạn sau $2$ nước đầu tiên (Bảng 2a) theo chiến thuật bạn cần phải đặt vào ô $x_2$ một số để cho $m$ đạt cực đại cho phép (bổ sung cột). Trong trường hợp này cực đại $m$ có thể đạt bởi nước $x_2 = 1$, khi đó tích các số của cột giữa bằng $15$, hoặc bởi nước $x_2 = 9$ cho tích bằng $135$. Vì $\dfrac{71}{15} > \dfrac{135}{71}$ nên phải chọn $x_2 = 1$ (như Bảng 2b). Sau nước tiếp theo của đối phương $x_6 = 4$ (Bảng 2b) bạn cần phải bổ sung dòng vào $x_4$ để cho $m$ đạt cực tiểu, đó là $x_4 = 6$.

## IV. Hai trường hợp riêng

1. Nếu người chơi có tích $1 \cdot 2 \cdot 3$ hoặc $1 \cdot 2 \cdot 4$ hoặc $6 \cdot 8 \cdot 9$ hoặc $7 \cdot 8 \cdot 9$ thì anh ta sẽ thắng bất kể các số còn lại được phân bố trong bảng như thế nào.

   Chẳng hạn ta hãy chứng minh rằng khi trong bảng có cột số $1, 2, 4$ người đi trước sẽ thắng. Nếu bảng thể hiện như Bảng 3 thì:

   | | | |
   |---|---|---|
   | $1$ | $x_2$ | $x_3$ |
   | $2$ | $x_5$ | $x_6$ |
   | $4$ | $x_8$ | $x_9$ |

   *Bảng 3*

   $$\frac{x_2x_5x_8 + x_3x_6x_9}{2} \ge \sqrt{x_2x_5x_8x_3x_6x_9} = \sqrt{3 \cdot 5 \cdot 6 \cdot 7 \cdot 8 \cdot 9} > 212.$$
   Nghĩa là $S_1 \ge 1 \cdot 2 \cdot 4 + 425 = 433$.

   Mặt khác, giá trị của tổng $S_2$ cực đại khi các số $x_2$ và $x_3$ nhỏ hơn $x_5$ và $x_6$ rồi các số này đến lượt lại nhỏ hơn $x_8$ và $x_9$. Như vậy:
   $$S_2 \le 1 \cdot 3 \cdot 5 + 2 \cdot 6 \cdot 7 + 4 \cdot 8 \cdot 9 = 387,$$
   tức $S_1 > S_2$ là điều khẳng định.

2. Đôi khi trong khi chơi được dùng "mẹo" nếu đối phương đi kém khôn ngoan. Chẳng hạn trong tình huống như trên Bảng 4, dù người thứ ba đi thế nào *(tức người đi sau)* thì người thứ nhất cũng có thể và cần phải đặt các số $1, 2$ vào một cột, còn $8, 9$ vào cột kia. Tính cách khả năng khác nhau để thấy rằng điều đó bảo đảm cho người đi trước chiến thắng.

   | | | |
   |---|---|---|
   | $3$ | $6$ | $5$ |
   | $4$ | | |
   | $7$ | | |

   *Bảng 4*

## Nói lại đôi lời về bài toán T7/230

Toàn bộ phần từ dòng $22$ (trên xuống) đến dòng $29$ (trên xuống) của cột bên trái trang $6$ Tạp chí THVTT số $12$ ($234$)/$1996$ nay xin được sửa lại như sau:

*"Cũng với giả thiết như vậy đối với $a, b, c, n$ có $3$ bạn đã đưa ra BĐT:*
$$S_n \ge \frac{3\sqrt[4]{2^n - 1}}{2} \tag{*}$$
*và dấu "$=$" xảy ra $\Leftrightarrow a = b = c$. Tuy nhiên, các bạn đã chứng minh sai BĐT đó. Hơn thế, ta còn có thể chứng minh $(*)$ là BĐT sai!"*

Thành thật xin lỗi bạn đọc về sơ suất mà tôi đã để xảy ra và rất mong nhận được sự lượng thứ của các bạn.

*Nguyễn Khắc Minh*
