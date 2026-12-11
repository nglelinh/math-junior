---
layout: thtt_article
title: "Bàn về một sự mở rộng"
slug: "07-ban-ve-mot-su-mo-rong"
section: "Trao đổi"
author: "Nguyễn Khắc Minh (Hà Nội)"
issue: 244
month: "10"
year: 1997
magazine_pages: "15–16"
pages: "15–16"
lang: vi
permalink: /thtt/244/07-ban-ve-mot-su-mo-rong/
---

Ấy là tôi muốn nói về bài: *"Mở rộng bài thi toán Quốc tế 1992"* của học sinh Nguyễn Tuấn Hải, đã được đăng trên Tạp chí TH & TT số 7(241)/1997. Trong bài báo đó, xuất phát từ:

**Bài toán 1:** Cho $9$ điểm trong không gian, trong đó không có $4$ điểm nào nằm trong cùng một mặt phẳng. Tất cả những điểm này đều được nối với nhau từng cặp bằng đoạn thẳng. Mỗi đoạn thẳng hoặc được tô màu xanh, hoặc màu đỏ, hoặc không được tô màu. Tìm số $k$ nhỏ nhất sao cho với mọi cách tô màu $k$ đoạn thẳng tùy ý, ta đều tìm được một tam giác có các cạnh cùng màu. *(Bài 3 – Đề thi IMO 1992).*

N.T. Hải đã đề xuất và giải quyết:

**Bài toán 2:** Cho $n$ điểm trong không gian ($n \ge 6$), trong đó không có $4$ điểm nào đồng phẳng. Tất cả những điểm này đều được nối với nhau từng cặp bằng đoạn thẳng. Mỗi đoạn thẳng hoặc được tô bởi một trong hai màu xanh, đỏ hoặc không được tô màu. Tìm số $k$ nhỏ nhất sao cho với mọi cách tô màu $k$ đoạn thẳng tùy ý, ta đều tìm được một tam giác có các cạnh cùng màu.

**Bài toán 3:** Cho $m, n \in \mathbb{N}^*$. Cho $m$ màu và cho $n$ điểm trong không gian, mà không có $4$ điểm nào đồng phẳng. Tất cả những điểm này đều được nối với nhau từng cặp bằng đoạn thẳng. Mỗi đoạn thẳng hoặc được tô bởi một trong $m$ màu đã cho, hoặc không được tô màu. Tìm số $k$ nhỏ nhất sao cho với mọi cách tô màu $k$ đoạn thẳng tùy ý, ta đều tìm được một tam giác có các cạnh cùng màu.

## Phân tích lời giải Bài toán 2

Việc giải quyết Bài toán 2 được N.T. Hải thực hiện bằng cách chứng minh hai mệnh đề (M.Đ.) sau:

- **M.Đ.1:** Với mọi cách tô màu $f(n) = \dfrac{n^2 - 3n + 12}{2}$ đoạn thẳng tùy ý, ta đều tìm được một tam giác có $3$ cạnh cùng màu.
- **M.Đ.2:** Tồn tại một cách tô màu $f(n) - 1$ đoạn thẳng sao cho không có tam giác nào có $3$ cạnh cùng màu.

Có thể thấy, nếu đi theo hướng trên thì M.Đ.2 là một "cửa ải" trong quá trình công phá Bài toán 2. Một phương pháp vượt qua "cửa ải" này trong các trường hợp riêng, khi $n = 6, 7, 8, 9, 10$, đã được G.S. Hoàng Chúng trình bày trong bài báo *"Nhân một bài thi học sinh giỏi"* (xem TH & TT số 6(192)/1993, trang 1–3). Và, N.T. Hải đã sử dụng chính phương pháp đó để vượt qua "cửa ải" nói trên trong trường hợp tổng quát. Cụ thể, sau khi khẳng định tính đúng đắn của M.Đ.2 trong các trường hợp $n = 6, 7$ (bằng các kết quả mà G.S. Hoàng Chúng đã chỉ ra), N.T. Hải viết tiếp *(xin trích nguyên văn)*:

> *"Với khẳng định dựng được với $n$ điểm, ta xây dựng cách tô màu cho $(n + 1)$ điểm như sau: Chọn điểm $A_i$ nào đó ($i \in \{1, 2, \dots, n\}$) mà nó nối với $n - 1$ điểm khác trong hệ $n$ điểm $A_j$. Ta không tô màu $A_{n+1}A_i$, còn $A_{n+1}A_j$ ($j \ne i$) được tô cùng màu với $A_iA_j$. Khi đó trong hệ $(n + 1)$ điểm số đoạn thẳng được tô màu là:*
> $$\frac{n(n - 1)}{2} - (n - 5) + (n - 1) = f(n + 1) - 1$$
> *mà không có tam giác mà có $3$ cạnh cùng màu."*

Thiết nghĩ, chúng ta cần phải hiểu thuật toán tô màu, mà N.T. Hải đã mô tả ở trên, một cách rõ ràng hơn như thế này: *"Giả sử, với hệ gồm $n$ điểm ($n \ge 6$) ta đã có điều cần chứng minh (tức M.Đ.2). Xét hệ gồm $n + 1$ điểm $A_1, A_2, \dots, A_n, A_{n+1}$ và tất cả các đoạn thẳng $A_iA_j$, mà $1 \le i < j \le n + 1$. Dựa vào giả thiết quy nạp, ta tô màu $f(n) - 1$ đoạn thẳng, mà cả $2$ đầu mút của mỗi đoạn đều thuộc tập điểm $\{A_1, A_2, \dots, A_n\}$, sao cho không có tam giác nào có $3$ cạnh cùng màu. Chọn điểm $A_i$, $i \in \{1, 2, \dots, n\}$, mà tất cả các đoạn thẳng $A_iA_j$, $j = \overline{1, n}$ và $j \ne i$, đều đã được tô màu. (Ta sẽ gọi một điểm $A_i$ như thế là **điểm đặc biệt**.) Tiếp theo, không tô màu đoạn $A_{n+1}A_i$ và tô mỗi đoạn $A_{n+1}A_j$, $j = \overline{1, n}$ và $j \ne i$ bởi màu của đoạn $A_iA_j$."*

Từ cách hiểu này (mà theo tôi, đó là cách hiểu đúng duy nhất), dễ thấy: Cách chứng minh M.Đ.2 của N.T. Hải chỉ đúng, khi $\forall n \ge 6$ trong hệ gồm $n$ điểm luôn tồn tại điểm đặc biệt. Và, về các điểm đặc biệt, chúng ta có:

1. Số điểm đặc biệt của hệ gồm $6$ điểm bằng $4$. (Điều này được suy ra từ tính đúng đắn của M.Đ.2 trong trường hợp $n = 6$.)
2. Số điểm đặc biệt (nếu có) của hệ gồm $n$ điểm nhiều hơn số điểm đặc biệt của hệ gồm $n + 1$ điểm đúng $1$. (Điều này được suy ra từ việc đọc chậm thuật toán tô màu của N.T. Hải, mà tôi vừa trình bày lại ở trên!)

Hai nhận xét đơn giản trên đây cho thấy: nếu $n \ge 10$ thì trong hệ gồm $n$ điểm không có điểm đặc biệt. Và vì thế, đối với Bài toán 2, ngoài các kết quả mà G.S. Hoàng Chúng đã chỉ ra, N.T. Hải mới chỉ đưa ra thêm được một kết quả nhỏ: M.Đ.1.

## Bàn về Bài toán 3 và kết quả của P. Turan

Ta chuyển sang bàn về Bài toán 3. Đối với bài toán này, N.T. Hải đã cho kết quả sau: *"Nếu $n < u_m$ thì Bài toán không có lời giải, nếu $n \ge u_m$ thì $k = f(n, m)$; trong đó:*
$$f(n, m) = \frac{1}{2}\cdot(n^2 - 3n + 2u_m)$$
*và $u_m$ là số điểm ít nhất sao cho với mọi cách dùng $m$ màu để tô tất cả các đoạn thẳng nối $2$ điểm trong các điểm đó luôn tồn tại một tam giác có $3$ cạnh cùng màu."* Và N.T. Hải đã chứng minh kết quả trên bằng phương pháp hoàn toàn tương tự phương pháp giải Bài toán 2. Bởi thế, không thể nói rằng N.T. Hải đã giải được Bài toán 3. Tuy nhiên, đúng như N.T. Hải đã nhận xét, trong trường hợp riêng, khi $n = u_m$ thì $k = f(u_m, m)$. Do đó, khi phân tích lời giải Bài toán 3 bằng cách tương tự như cách phân tích lời giải Bài toán 2 ở trên, ta sẽ thấy: nếu $u_m \le n \le 2(u_m - 1)$ thì $k = f(n, m)$ là kết quả đúng. Vì vậy, phải khẳng định rằng N.T. Hải đã giải được Bài toán 3 trong các trường hợp riêng, khi $n \le 2(u_m - 1)$.

Để kết thúc bài viết này, tôi xin nói đôi điều về một đóng góp quan trọng hơn cả của N.T. Hải cho việc săn lùng lời giải các Bài toán 2, 3. Đóng góp ấy nằm ở lời đề nghị trong phần cuối bài báo của N.T. Hải: *"Các bạn hãy thử chứng minh rằng trong trường hợp $m = 1$ thì $k = \left[\dfrac{n^2}{4}\right] + 1$."* (Thay cho "$k$", trong nguyên bản là "$f(n)$" — N.K.M.). Kết quả mà N.T. Hải nêu ra trong lời đề nghị trên là một kết quả quen biết, đã được nhà toán học P. Turan chứng minh và công bố vào năm 1941. Bởi thế, tôi đồng ý với N.T. Hải, ở đây bạn đọc nên thử chứng minh sự trùng hợp, khi $m = 1$, giữa kết quả của N.T. Hải và kết quả của P. Turan — một kết quả đã được công nhận. Nói một cách khác, *"bạn đọc hãy thử chứng minh rằng:*
$$\frac{1}{2}(n^2 - 3n + 2u_1) = \left[\frac{n^2}{4}\right] + 1 \quad \forall n \ge u_1 = 3.\text{"}$$

Các bạn học sinh thân mến, xin chúc các bạn thu được nhiều điều bổ ích và lí thú qua lời đề nghị, tưởng như bé nhỏ, trên đây.
