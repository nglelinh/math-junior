---
layout: thtt_article
title: "Bài toán Waring"
slug: "04-bai-toan-waring"
section: "Chuyên đề toán học"
author: "Ngô Việt Trung (Hà Nội)"
issue: 245
month: "11"
year: 1997
magazine_pages: "10, 9"
pages: "10, 9"
lang: vi
permalink: /thtt/245/04-bai-toan-waring/
---

Nhiều người trong chúng ta đã biết đến Định lý Lagrange nói rằng mọi số tự nhiên đều là tổng của $4$ số bình phương. Có thể xem chứng minh định lý này trong bài báo *"Định lý Euler–Lagrange về tổng của bốn bình phương"* của Trần Xuân Đài, Tạp chí *Toán học và Tuổi trẻ* số 2/1997, hay trong cuốn sách *"Toán học và những suy luận có lý"* của Pólya do Nhà xuất bản Giáo dục in năm 1995.

Cũng giống như nhiều kết quả số học cổ điển khác, Định lý Lagrange cũng có một nguồn gốc lâu đời. Bachet (người đã viết cuốn sách đầu tiên về giải trí toán học) khi biên tập cuốn sách *"Số học"* của nhà toán học cổ đại Diophantus đã phát hiện ra rằng cuốn sách này có đề cập đến bài toán cần bao nhiêu số bình phương để biểu diễn một số tự nhiên. Ông ta đã thử biểu diễn các số nhỏ hơn $325$ và qua đó đã khẳng định rằng các số tự nhiên đều là tổng của nhiều nhất $4$ số bình phương (không có chứng minh). Như Pólya bình luận thì Bachet đã gặp may vì điều khẳng định này đúng. Lịch sử toán học đã cho thấy rất nhiều các quy luật số học nổi tiếng chỉ đúng cho các số tự nhiên nhỏ nhưng lại không đúng cho các số tự nhiên thật lớn.

Người đầu tiên chứng minh được điều khẳng định trên của Bachet là nhà toán học vĩ đại Fermat. Trong một bức thư gửi cho Pascal năm 1638, Fermat đã mô tả một cách chứng minh cho định lý trên. Sau đó gần 150 năm, nhà toán học Pháp Lagrange đã sử dụng một số kết quả của Euler để đưa ra một chứng minh cực kỳ sáng sủa như chúng ta đã biết qua bài báo trong tạp chí *Toán học và Tuổi trẻ* số 2/1997.

Định lý Lagrange đã dẫn đến việc xét bài toán tổng quát là cần đến bao nhiêu lũy thừa bậc $k$ cho trước để biểu diễn một số tự nhiên. Bài toán này được đề cập đến lần đầu tiên bởi Waring, một nhà toán học Anh cùng thời với Lagrange. Ông này cho rằng mọi số tự nhiên đều có biểu diễn thành tổng của một số hữu hạn cho trước các lũy thừa bậc $k$ của các số tự nhiên (lũy thừa bậc $2$ là các số bình phương và lũy thừa bậc $3$ là các số lập phương). Lại theo cách nói của Pólya thì Waring đã gặp may vì điều này sau đó đã được nhà toán học Đức Hilbert, người được coi là cha đẻ của nền toán học hiện đại, chứng minh. Tuy nhiên vấn đề là phải xác định số $g(k)$ nhỏ nhất sao cho mọi số tự nhiên đều có thể biểu diễn thành tổng của $g(k)$ lũy thừa bậc $k$ của các số tự nhiên. Ví dụ như ta có $g(2) = 4$ theo Định lý Lagrange.

## Trường hợp $k = 3$ và $k = 4$

Trước tiên ta hãy xét trường hợp $k = 3$. Ba số lập phương ban đầu là $1, 8, 27$. Ta có thể thấy ngay rằng $7$, số cuối cùng trước $8$, chỉ có thể là tổng của các số $1$. Tương tự như vậy:
$$15 = 8 + 1 + 1 + 1 + 1 + 1 + 1 + 1$$
cần đến $8$ số lập phương, và
$$23 = 8 + 8 + 1 + 1 + 1 + 1 + 1 + 1 + 1$$
cần đến $9$ số lập phương. Ta có thể dự đoán là $31 = 3 \cdot 8 + 7$ cần đến $10$ số lập phương. Tuy nhiên, $31$ lớn hơn $27$ là một số lập phương mới. Do đó:
$$31 = 27 + 1 + 1 + 1 + 1$$
chỉ cần đến $5$ số lập phương. Nếu ta chịu khó thử tiếp thì ta sẽ thấy số đầu tiên sau $23$ cần đến $9$ số lập phương là $239$. Từ $240$ đến $12000$ không còn số nào cần đến $9$ số lập phương nữa. Đến đây ta có thể dự đoán rằng mọi số tự nhiên đều là tổng của nhiều nhất $9$ số lập phương, có nghĩa là $g(3) = 9$. Dự đoán này được chứng minh năm 1909 bởi nhà toán học Đức Wieferich. Trước đó, một nhà toán học Đức khác là Landau đã chứng minh được rằng bắt đầu từ một số nào đó trở đi thì mọi số tự nhiên đều là tổng của $8$ số lập phương.

Cần phải chú ý rằng là nếu ta cho phép sử dụng các số nguyên âm thì mọi số nguyên đều là tổng của $5$ số lập phương. Thật vậy, mọi số nguyên $n$ đều có thể viết dưới dạng:
$$n = n^3 + (k - 1)^3 + (k - 1)^3 + (-k)^3 + (k + 1)^3$$
với $k = (n - n^3)/6$. *(Kiểm tra: $(k-1)^3 + (k-1)^3 - k^3 + (k+1)^3 = (2k^3 - 6k^2 + 6k - 2) - k^3 + (k^3 + 3k^2 + 3k + 1) \dots$ thực tế đồng nhất thức chuẩn của Oltramare dùng $6k = n - n^3$ với $n^3 + (k-1)^3 + (-k)^3 + (-k)^3 + (k+1)^3 = n^3 + 6k = n$; bản in gốc in nhầm dấu của một hạng tử $(k-1)^3$ thay cho $(-k)^3$).*

Bây giờ ta sẽ xét trường hợp $k = 4$. Có thể thử để thấy rằng mọi số tự nhiên có lẽ đều là tổng của $19$ số tứ phương (lũy thừa bậc bốn). Số tự nhiên đầu tiên cần đến đúng $19$ số tứ phương là $79 = 4 \cdot 16 + 15 \cdot 1$. Nhiều nhà toán học đã đổ mồ hôi để chứng minh điều trên mà không được. Năm 1925 hai nhà toán học Anh Hardy và Littlewood đã chứng minh rằng có một số tự nhiên $N$ sao cho mọi số tự nhiên lớn hơn $N$ đều là tổng của $19$ số tứ phương. Vấn đề còn lại là phải thử xem các số tự nhiên nhỏ hơn $N$ có thể biểu diễn bởi $19$ số tứ phương không. Nhưng số $N$ này lại lớn đến mức là các máy tính hiện nay không đủ sức để giải quyết bài toán cụ thể này.

## Trường hợp tổng quát

Trong trường hợp tổng quát Waring đã đưa ra giả thuyết mọi số tự nhiên $n$ đều là tổng của $2^k + q - 2$ lũy thừa bậc $k$ của các số tự nhiên, trong đó $q$ là số tự nhiên lớn nhất nhỏ hơn hay bằng $(3/2)^k$. Do số $n = 2^k q - 1$ *(bản in gốc in nhầm $2^k q + 1$)* cần đến đúng từng ấy số lũy thừa bậc $k$ để biểu diễn nên giả thuyết này có thể phát biểu như sau:
$$g(k) = 2^k + q - 2.$$

Nếu $k = 2, 3, 4, 5$ thì $q = 2, 3, 5, 7$ và do đó $2^k + q - 2 = 4, 9, 19, 37$. Như ta đã thấy ở trên thì giả thuyết đã được chứng minh cho $k = 2, 3$. Đối với $k = 4, 5$ người ta mới chỉ chứng minh được rằng:
$$g(4) \le 35,$$
$$g(5) \le 54$$
*(bản in gốc in nhầm dấu $\ge$ ở $g(5) \le 54$).*

Nếu ai trong chúng ta có thể làm giảm các số $35$ và $54$ chặn trên $g(4)$ và $g(5)$ (dù chỉ là một đơn vị) thì đó cũng là một bước tiến lớn vì các chặn trên này đã tồn tại khá lâu mặc sức mọi cuộc tấn công. Đối với $k \ge 6$ thì người ta đã chỉ ra được rằng giả thuyết trên sẽ đúng nếu bất đẳng thức sau đúng:
$$\left(\frac{3}{2}\right)^k - q < 1 - \frac{q}{2^k}.$$

Hiện nay bất đẳng thức này đã được chứng minh đúng cho $k \le 200000$. Như vậy giả thuyết trên đúng với $k$ từ $6$ đến $200000$. Người ta cũng chưa tìm thấy một số $k$ nào không thỏa mãn bất đẳng thức trên.

Bất đẳng thức trên tuy đơn giản nhưng lại là một thách thức lớn đối với những người làm toán. Năm 1957 nhà toán học Đức Mahler đã chứng minh được rằng chỉ có thể có một số hữu hạn các số nguyên dương $k$ không thỏa mãn bất đẳng thức trên. Điều này làm chúng ta liên tưởng đến quá trình giải quyết giả thuyết Fermat nói rằng phương trình
$$x^k + y^k = z^k$$
không có nghiệm nguyên dương nếu $k > 2$. Trước khi giả thuyết Fermat được giải quyết hoàn toàn năm 1994 bởi nhà toán học Anh Wiles thì nhà toán học Đức Faltings đã chứng minh rằng phương trình trên chỉ có thể có một số hữu hạn các nghiệm nguyên. Kết quả này đã đem lại vinh quang cho Faltings được nhận giải thưởng Fields được coi như giải Nobel cho các nhà toán học.
