---
layout: thtt_article
title: "Tiếp tục suy luận trên bàn cờ"
slug: "02-tiep-tuc-suy-luan-tren-ban-co"
section: "Bài viết chuyên đề"
category: "Bài viết chuyên đề"
author: "Lê Việt Nga"
issue: 108
month: "5–6"
year: 1979
magazine_pages: "4–5"
pages: "4–5"
lang: vi
permalink: /thtt/108/02-tiep-tuc-suy-luan-tren-ban-co/
prev_url: /thtt/108/01-ve-bai-toan-ac-non/
next_url: /thtt/108/03-giai-bai-ky-truoc-105/
---

Trong hai số báo 101 và 105, bạn Lê Thống Nhất đã giới thiệu với các bạn một loạt các bài toán trên bàn cờ, mà chủ yếu là các bài toán phủ và chia bàn cờ. Lần này tôi xin bổ sung một số kiểu suy luận khác trên bàn cờ mà qua đó mong các bạn được làm quen với nhiều bài toán thú vị.

## 1. Phủ chắc chắn bàn cờ bởi các đôminô

Trước hết ta gọi các đường kẻ trên bàn cờ là các đường giới hạn. Bàn cờ $m \times n$ gọi là được phủ chắc chắn bởi các đôminô nếu nó được phủ kín bởi các đôminô không chồng lên nhau và nếu chia bàn cờ theo bất cứ đường giới hạn nào cũng sẽ cắt ít nhất một hình đôminô.

Ta xét bài toán trên bàn cờ $100 \times 4$:

**Bài toán 1.** Chứng minh rằng bàn cờ $100 \times 4$ là bàn cờ không thể phủ chắc chắn bởi các đôminô.

*Lời giải.* Ta thấy bàn cờ $100 \times 4$ khi được chia đôi bởi bất cứ đường giới hạn nào thì mỗi phần cũng có một số chẵn ô.

Giả sử bàn cờ được phủ kín bởi các đôminô không chồng lên nhau thì ở mỗi phần có $2$ loại ô:

- loại ô bị phủ bởi đôminô không bị cắt $\text{(I)}$;
- loại ô bị phủ bởi đôminô bị cắt $\text{(II)}$.

Ta thấy ngay số ô của loại $\text{I}$ là số chẵn, vì mỗi đôminô không bị cắt sẽ phủ $2$ ô của bàn cờ. Do tổng số ô của $2$ loại ở mỗi phần là số chẵn, nên suy ra số ô loại $\text{II}$ ở mỗi phần cũng là số chẵn. Như vậy số các đôminô bị cắt là số chẵn. Như vậy nếu tất cả $102$ đường giới hạn đường nào cũng cắt đôminô thì ít nhất trên bàn cờ phải có $102 \times 2 = 204$ đôminô. Nhưng bàn cờ được phủ kín bởi $200$ đôminô. Vậy ít nhất phải có đường giới hạn không cắt đôminô nào. Suy ra bàn cờ $100 \times 4$ không thể phủ chắc chắn bởi các đôminô.

Các bạn hãy áp dụng cách lập luận trên cho bàn cờ $6 \times 6$, sau đó các bạn thử xét bàn cờ $8 \times 8$ xem sao? Người ta đã chứng minh được:

> *«Mọi bàn cờ có diện tích chẵn và mỗi chiều lớn hơn $4$ (trừ bàn cờ $6 \times 6$) đều có thể được phủ chắc chắn».*

Các bạn hãy tự chứng minh mệnh đề đó.

## 2. Vài bài toán về bước đi của con ngựa

Phải nói rằng con ngựa là con cờ đi lắt léo nhất trên bàn cờ, vậy mà đối với nó lại nảy ra nhiều bài toán thú vị.

**Bài toán 2.** Trên mỗi ô của một bàn cờ có số ô là một số lẻ, người ta đặt một con ngựa. Liệu có thể cho mỗi con ngựa cùng đi một bước sao cho mỗi ô lại có đúng một con ngựa hay không?

*Lời giải.* Trên bàn cờ đó ta cũng có các ô trắng và các ô đen xen kẽ nhau sao cho không có $2$ ô trắng hoặc $2$ ô đen nào chung cạnh. Như vậy ta sẽ gọi các con ngựa đứng ở ô trắng là ngựa trắng, còn các con ngựa đứng ở ô đen là ngựa đen. Nếu mỗi con ngựa đều đi một bước và ở mỗi ô lại có đúng một con ngựa, thì do cách đi của con ngựa nên các con ngựa trắng sẽ nhảy vào các ô đen và các con ngựa đen sẽ nhảy vào các ô trắng. Suy ra số ngựa trắng và ngựa đen là như nhau. Suy ra số ô bàn cờ là chẵn, mâu thuẫn với giả thiết bàn cờ có số ô lẻ. Vậy không thể cho mỗi con đều đi một bước để sau đó mỗi ô lại có đúng một con.

**Bài toán 3.** Con ngựa có thể đi từ góc này của bàn cờ thông thường tới góc đối diện sao cho đi qua mỗi ô của bàn cờ đúng một lần được không?

*Lời giải.* Không thể được, giả sử ô ở góc con ngựa xuất phát là ô đen thì sau một số lẻ bước con ngựa phải tới ô trắng. Do con ngựa phải đi qua mỗi ô của bàn cờ đúng một lần để cuối cùng tới ô đối diện với ô xuất phát nên nó đến ô này ở bước thứ $63$. Số bước đi lẻ nên suy ra ô này là ô trắng. Mâu thuẫn vì nếu ô xuất phát là ô đen thì ô ở góc đối diện cũng phải là ô đen.

Trước khi sang bài toán 4, ta hiểu rằng một bàn cờ gọi là *đóng với hành trình của con ngựa* nếu con ngựa có thể đi qua mỗi ô đúng một lần và trở về ô xuất phát.

Ta thấy ngay nếu bàn cờ đóng với hành trình con ngựa thì phải có số ô chẵn vì đối với một hành trình kín của con ngựa thì số ô đen mà con ngựa đi qua sẽ bằng số ô trắng mà nó đi qua. Vì vậy bất cứ bàn cờ nào có số ô trắng khác số ô đen thì không đóng với hành trình con ngựa.

Ta xét bài toán:

**Bài toán 4.** Chứng minh rằng với mọi số tự nhiên $n$ thì bàn cờ $n \times 4$ không đóng với hành trình con ngựa.

*Lời giải.* Giả sử với số tự nhiên $n$ nào đó, bàn cờ $n \times 4$ đóng với hành trình con ngựa. Như vậy tại mỗi ô phải có một bước *vào* và một bước *ra* của con ngựa, tức là phải có một bước con ngựa đi vào ô ấy và một bước con ngựa từ ô ấy đi ra. Ta hình dung bàn cờ này gồm $4$ dải ô, hai dải ở ngoài ta gọi là *biên*, còn hai dải ở trong ta gọi là *giữa*.

Ta thấy từ ô ở biên, con ngựa chỉ có thể đi vào ô ở giữa. Do có $2n$ ô ở biên nên phải có $2n$ bước vào ô ở giữa. Do mỗi ô đi qua đúng một lần nên ở mỗi ô giữa chỉ còn có một bước ra. Nhưng bước ra này không thể đi tới một ô ở giữa vì tất cả các ô ở giữa đã có một bước vào, vậy bước ra này phải từ ô ở giữa đó đi tới ô ở biên.

Vậy con ngựa phải lần lượt từ biên vào giữa rồi ra biên, rồi vào giữa, v.v... cứ xen kẽ nhau như vậy trong suốt hành trình. Do mỗi bước thì con ngựa đi từ ô màu này đến ô màu khác, nên suy ra tất cả các ô ở giữa cùng màu và các ô ở biên cùng màu, vô lí. Vậy bàn cờ $n \times 4$ không đóng với hành trình con ngựa với mọi số tự nhiên $n$.

Các bạn hãy giải bài toán:

**Bài toán 5.** Con ngựa không thể đi tới tất cả các ô trên bàn cờ $4 \times 4$, mà qua mỗi ô đúng một lần.

Đối với bài toán tổng quát người ta đã tìm được các kết quả hay:

- Với bàn cờ $n \times n$, con ngựa có thể đi tới tất cả các ô của bàn cờ mà qua các ô đúng một lần nếu $n \equiv 1 \pmod 4$, hoặc $n \equiv 2 \pmod 4$, hoặc $n \equiv 0 \pmod 4$ nếu $n > 4$. Hai trường hợp sau do N. Nhextvetaev là một học sinh ở Lêningrat (Liên Xô) tìm ra. Ngoài ra Nhextvetaev còn đưa ra một hành trình tổng quát cho con ngựa với bàn cờ $n \times n$ khi $n \ge 15$.
- Người ta cũng tìm được bàn cờ $7 \times 7$, $11 \times 11$ cũng thỏa mãn để con ngựa đi hết các ô của bàn cờ mà qua mỗi ô đúng một lần.
- Không những thế người ta còn xét các bài toán đối với các bàn cờ trong không gian, chẳng hạn như con ngựa đi hết các ô lập phương của bàn cờ $4 \times 4 \times 4$ và đi hết các ô vuông trên $6$ mặt của hình lập phương $8 \times 8 \times 8$, sao cho không đi qua nơi nào quá một lần.

## 3. Vài bài toán về con xe

**Bài toán 6.** Trên bàn cờ $n \times n$ xếp $k$ con xe ở vị trí mỗi con không ở cùng hàng với quá $1$ con xe khác. Chứng minh $k \le 4n/3$.

*Lời giải.* Giả sử có $k$ con xe xếp như điều kiện của bài toán. Ở mỗi ô có con xe đứng bắt đầu ta ghi số $0$. Sau đó ta xét trên các hàng ngang:

- Nếu hàng nào có $1$ con xe thì ô có con xe ta cộng với $2$.
- Nếu hàng nào có $2$ con xe thì ô có con xe ta cộng với $1$.

Tiếp đó ta lại làm với các hàng dọc tương tự như vậy. Cuối cùng ở các ô có con xe đứng chỉ có thể được ghi số $3$ hay số $4$.

Vậy tổng $S$ các số ghi ở các ô có con xe đứng phải thỏa mãn: $3k \le S$.

Mặt khác: ở mỗi hàng ngang ta cộng không quá $2$. Vậy sau khi làm các hàng ngang ta cộng vào không quá $2n$.

Tương tự với các hàng dọc. Do đó toàn bộ bàn cờ ta cộng vào không quá $4n$. Tức là:

$$S \le 4n.$$

Suy ra: $3k \le 4n \iff k \le 4n/3$.

Khi $n = 8$ thì số $k$ lớn nhất là $10$; các bạn hãy thử xếp $10$ con xe thỏa mãn bài toán trên bàn cờ $8 \times 8$.

Các bạn hãy làm hai bài toán sau đây:

**Bài toán 7.** Trên $64$ ô của bàn cờ lần lượt viết các số từ $1$ đến $64$, theo thứ tự từ trên xuống dưới và mỗi hàng ngang thì từ trái sang phải.

Hãy tìm tổng các số ghi ở $8$ ô mà $8$ con xe đứng ở vị trí không thể ăn được lẫn nhau.

**Bài toán 8.** Đánh số các hàng ngang từ trên xuống dưới và đánh số các hàng dọc từ trái sang phải. Ở mỗi ô bàn cờ ta ghi con số là tích của chỉ số hàng ngang và chỉ số hàng dọc. Hãy tìm giá trị lớn nhất của tổng các số ở $n$ ô mà $n$ con xe đứng ở vị trí không ăn được lẫn nhau trên bàn cờ $n \times n$.

Tôi tạm dừng bài viết ở đây, mong các bạn có nhiều tìm tòi mới.
