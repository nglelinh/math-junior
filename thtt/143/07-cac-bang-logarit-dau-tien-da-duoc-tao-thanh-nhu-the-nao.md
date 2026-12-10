---
layout: thtt_article
title: "Các bảng lôgarit đầu tiên đã được tạo thành như thế nào?"
slug: "07-cac-bang-logarit-dau-tien-da-duoc-tao-thanh-nhu-the-nao"
section: "Lịch sử toán học"
author: "Phạm Văn Hoàn"
issue: 143
month: "5–6"
year: 1985
magazine_pages: "14–16"
lang: vi
permalink: /thtt/143/07-cac-bang-logarit-dau-tien-da-duoc-tao-thanh-nhu-the-nao/
---

Chúng ta thường sử dụng các bảng lôgarit để tính giá trị của các biểu thức phức tạp.

Chắc rằng chúng ta cũng có lúc tự hỏi các bảng lôgarit đầu tiên đã được tạo thành như thế nào, những ai đã làm ra các bảng đó, bằng con đường nào và phải vượt qua khó khăn gì?

Lịch sử tạo thành các bảng lôgarit đầu tiên khá lý thú và bổ ích. Chúng ta hãy cùng nhau ôn lại chặng đường lịch sử đó.

Tư tưởng của các bảng lôgarit đã được nhà toán học lỗi lạc người Hi Lạp là Acsimet (287–212 trước Công nguyên) nêu lên trong việc xét mối quan hệ giữa cấp số nhân có số hạng đầu là $1$, công bội là $10$, và cấp số cộng có số hạng đầu là $0$, công sai là $1$:

$$\begin{array}{c|ccccccc}
\div\!\!\div & 1 & 10 & 100 & 1000 & 10.000 & 100.000 & 1.000.000 \\
\div & 0 & 1 & 2 & 3 & 4 & 5 & 6
\end{array}$$

Acsimet đã nhận xét rằng muốn tìm tích của hai số hạng của cấp số nhân, thí dụ $100 \times 1000$, thì có thể tính tổng hai số hạng tương ứng của cấp số cộng, $2 + 3 = 5$, rồi lấy số hạng của cấp số nhân tương ứng với số hạng của cấp số cộng là $5$, tức là lấy số $100000$. Cũng vậy, muốn tìm thương của hai số hạng của cấp số nhân, thí dụ $1000000 : 10000$, thì có thể tính hiệu hai số hạng tương ứng của cấp số cộng, $6 - 4 = 2$, rồi lấy số hạng của cấp số nhân tương ứng với số hạng của cấp số cộng là $2$, tức là lấy số $100$. Như vậy, có thể sử dụng mối quan hệ đã nêu giữa cấp số nhân và cấp số cộng để đơn giản hóa việc tính toán bằng cách thay thế phép nhân bằng phép cộng, phép chia bằng phép trừ. Tuy nhiên từ nhận xét đó đến việc tạo thành các bảng tính Acsimet đã không thực hiện, và trong hơn 1700 năm sau Acsimet cũng không một nhà toán học nào thực hiện.

Vào năm 1544, cuốn sách «Số học đại cương» của nhà toán học người Đức là Mikhaiin Stiphen (1486–1567) ra đời, trong đó Stiphen đã phát triển tư tưởng của Acsimet. Stiphen đã xét mối quan hệ giữa cấp số nhân có số hạng chính là $1$, công bội là $2$, và cấp số cộng có số hạng chính tương ứng là $0$ và công sai là $1$, hai cấp số này được kéo dài ở cả hai phía bên phải và bên trái:

$$\begin{array}{c|ccccccccccc}
\div\!\!\div & \dots & \dfrac{1}{8} & \dfrac{1}{4} & \dfrac{1}{2} & 1 & 2 & 4 & 8 & 16 & 32 & 64 & \dots \\
\div & \dots & -3 & -2 & -1 & 0 & 1 & 2 & 3 & 4 & 5 & 6 & \dots
\end{array}$$

Như vậy, các phép nhân, chia, lấy lũy thừa, khai căn các số hạng của cấp số nhân có thể thay thế bởi các phép cộng, trừ, nhân, chia các số hạng tương ứng của cấp số cộng. Thí dụ: Việc tính tích $\dfrac{1}{8} \cdot 32$ có thể thay bởi việc tính tổng $-3 + 5 = 2$ (số hạng của cấp số nhân tương ứng với số hạng $2$ trong cấp số cộng là $4$, ta thấy $\dfrac{1}{8} \cdot 32 = 4$); việc tính thương $16 : \dfrac{1}{4}$ có thể thay bởi việc tính hiệu $4 - (-2) = 6$ (số hạng của cấp số nhân tương ứng với số hạng $6$ trong cấp số cộng là $64$, ta thấy $16 : \dfrac{1}{4} = 64$); tương tự, việc tính lũy thừa $4^3$ có thể thay bởi việc tính tích $2 \times 3 = 6$, và ta thấy $4^3 = 64$; việc tính căn $\sqrt[3]{64}$ có thể thay bởi việc tính thương $6 : 3 = 2$, và ta thấy $\sqrt[3]{64} = 4$. Tuy nhiên, Stiphen cũng không tiến thêm nữa để xây dựng các bảng tính. Trong cuốn sách «Số học đại cương» sau khi xét mối quan hệ giữa cấp số nhân và cấp số cộng đã nêu, Stiphen kết luận: «Có thể viết cả một cuốn sách về các tính chất đáng chú ý của các dãy số, nhưng tôi chỉ xin dừng ở đây và nhắm mắt đi qua».

Nhưng yêu cầu của thực tiễn cuộc sống và của các khoa học đang phát triển nhanh như thiên văn học, cơ học đã đòi hỏi các nhà bác học, các nhà tính toán phải tìm tòi các con đường đơn giản hóa quá trình tính toán phức tạp để tiết kiệm thời gian và sức lực con người. Vài chục năm sau sự ra đời của cuốn «Số học đại cương», một kỹ sư người Hà Lan Ximông Xtêvin (1548–1620), người đầu tiên ở Châu Âu sử dụng số thập phân, đã cho xuất bản bảng lãi kép, tức là bảng giá trị của biểu thức $(1 + r)^n$ với các giá trị tự nhiên khác nhau của $n$ và các giá trị khác nhau của $r$: $r = 0{,}01;\; 0{,}02;\; 0{,}03;\; 0{,}04, \dots$ Để có khái niệm về lãi kép, ta giả sử rằng chúng ta gửi vào quỹ tiết kiệm $1$ đồng trong $n$ năm, với lãi suất hàng năm là $p\%$. Cuối năm thứ nhất, vốn $1$ đồng và lãi $p/100$ đồng, cộng lại là $(1 + p/100)$ đồng. Cứ mỗi đầu năm, gửi $1$ đồng thì cuối năm có $(1 + p/100)$ đồng, và gửi $a$ đồng thì cuối năm có $a(1 + p/100)$ đồng. Như vậy, số tiền $(1 + p/100)$ đồng trong quỹ tiết kiệm gửi vào đầu năm thứ hai thì đến cuối năm thứ hai thành $(1 + p/100)\cdot(1 + p/100)$ đồng, tức là $(1 + p/100)^2$ đồng. Tiếp tục lý luận như vậy, đến cuối năm thứ $n$, trong quỹ tiết kiệm chúng ta sẽ có $(1 + p/100)^n$ đồng, hay $(1 + r)^n$ đồng với $r = \dfrac{p}{100}$. Ta thấy xuất hiện cấp số nhân sau đây:

$$\div\!\!\div\;\; 1 \quad (1 + r) \quad (1 + r)^2 \quad (1 + r)^3 \quad \dots \quad (1 + r)^n.$$

Rất có thể là việc biết các bảng như vậy đã thúc đẩy một nhà tính toán xuất sắc là Iốpxta Buớcghi người Thụy Sĩ sáng tạo ra các bảng tính có thể sử dụng được trong nhiều lĩnh vực chứ không chỉ trong lĩnh vực thương mại — tài chính như bảng tính của Xtêvin. Iốpxta Buớcghi (1552–1632) là một người thợ đồng hồ tinh xảo, một người thợ khéo về các dụng cụ thiên văn. Buớcghi tuy không có một học vấn toán học cao, nhưng là một người có tài năng độc đáo, rất kiên trì và nhiều nghị lực trong lao động sáng tạo. Trong việc làm các dụng cụ thiên văn và giúp các nhà thiên văn, Buớcghi phải thực hiện nhiều tính toán phức tạp. Các khó khăn gặp phải trong tính toán đã dẫn Buớcghi đến chỗ tìm cách thực hiện những tư tưởng do Stiphen đề xuất.

Các cấp số Stiphen nêu lên có dạng:

$$\begin{array}{c|ccccc}
\div\!\!\div & 1 & 1 + a & (1 + a)^2 & (1 + a)^3 & (1 + a)^4 \qquad (1) \\
\div & 0 & a & 2a & 3a & 4a \qquad (2)
\end{array}$$

với $a = 1$. Để có thể sử dụng các cấp số đó vào việc đơn giản hóa sự tính toán cần phải thu hẹp các khoảng giữa hai số hạng liên tiếp của chúng. Việc này có thể thực hiện bằng cách bổ sung vào cấp số nhân những số trung bình nhân của hai số hạng liên tiếp và vào cấp số cộng những số trung bình cộng của hai số hạng liên tiếp tương ứng. Thí dụ trong các cấp số của Stiphen ta bổ sung như sau:

$$\begin{array}{c|ccccccccc}
\div\!\!\div & 1 & \sqrt{1 \cdot 2} & 2 & \sqrt{2 \cdot 4} & 4 & \sqrt{4 \cdot 8} & 8 & \sqrt{8 \cdot 16} & 16 \\
\div & 0 & (0+1)/2 & 1 & (1+2)/2 & 2 & (2+3)/2 & 3 & (3+4)/2 & 4
\end{array}$$

Việc bổ sung như trên có thể kéo dài mãi nếu cần thiết. Để cho hai số hạng liên tiếp của các cấp số gần nhau, Buớcghi chọn công bội $q$ không phải là $2$ như trong cấp số nhân (1) của Stiphen mà là $q = 1 + 0{,}0001 = 1{,}0001$. Như vậy, công sai $a$ của cấp số cộng (2) không phải là $1$ nữa mà là $a = 0{,}0001$. Thay $a$ bởi $0{,}0001$ vào các cấp số (1), (2) thì được cấp số nhân và cấp số cộng có các số hạng rất gần nhau sau đây:

Biết số hạng $a_n$ của cấp số nhân ta tính số hạng $a_{n+1}$ của cấp số nhân bằng cách lấy $a_n$ nhân với công bội $1{,}0001$ và làm như sau:

$$a_{n+1} = a_n \times 1{,}0001 = a_n + 0{,}0001 a_n.$$

*Thí dụ:*

$$\begin{aligned}
a_1 &= 1{,}00010000 \\
a_2 &= 1{,}00010000 + 0{,}00010001 = 1{,}00020001 \\
a_3 &= 1{,}00020001 + 0{,}00010002 = 1{,}00030003 \qquad \text{v.v...}
\end{aligned}$$

| Cấp số nhân | Cấp số cộng |
| :--- | :---: |
| $1 = 1{,}000\,000\,00$ | $0{,}0000$ |
| $1 + 0{,}0001 = 1{,}000\,100\,00$ | $0{,}0001$ |
| $(1 + 0{,}0001)^2 = 1{,}000\,200\,01$ | $0{,}0002$ |
| $(1 + 0{,}0001)^3 = 1{,}000\,300\,03$ | $0{,}0003$ |
| $(1 + 0{,}0001)^4 = 1{,}000\,400\,06$ | $0{,}0004$ |
| $\dots$ | $\dots$ |
| $(1 + 0{,}0001)^{500} = 1{,}051\,264\,07$ | $0{,}0500$ |
| $(1 + 0{,}0001)^{10000} = 2{,}718\,145\,93$ | $1{,}0000$ |

Trên nguyên tắc đó Buớcghi đã thành lập bảng tính được xuất bản năm 1620 dưới đầu đề: «Bảng các cấp số cộng và nhân». Vì trong thời kỳ đó ở Châu Âu các nhà toán học mới bắt đầu sử dụng số thập phân cho nên để tránh số thập phân trong «bảng các cấp số cộng và nhân» Buớcghi đã tăng các số hạng của cấp số nhân lên $100000000$ lần và của cấp số cộng lên $100000$ lần như sau:

| Cấp số nhân | Cấp số cộng |
| :---: | :---: |
| $100\,000\,000$ | $0$ |
| $100\,010\,000$ | $10$ |
| $100\,020\,010$ | $20$ |
| $\dots$ | $\dots$ |

Để tạo nên bảng tính của mình Buớcghi đã phải lao động trong 8 năm. Tại sao phải một thời gian dài như vậy? Vì để tính các số hạng của cấp số nhân trong bảng, Buớcghi đã phải thực hiện hơn $230000000$ phép tính!

Đồng thời với Buớcghi và độc lập với Buớcghi, nhà toán học Nêpơ (1550–1617) ở Êcốt cũng phát triển tư tưởng của Stiphen, đã xét mối quan hệ giữa các số hạng của một cấp số nhân với các số hạng tương ứng của một cấp số cộng. Số hạng của cấp số cộng Nêpơ gọi là *lôgarit* của số hạng tương ứng trong cấp số nhân. Như vậy, trong bảng của Stiphen lôgarit của $2$ là $1$, của $8$ là $3$, của $1/4$ là $-2$, còn trong bảng của Buớcghi lôgarit của $271.814.593$ là $100000$. Thuật ngữ «lôgarit» đã được các nhà toán học sau này sử dụng và vẫn giữ ý nghĩa đó cho đến ngày nay. Nêpơ đã lấy công bội của cấp số nhân là $(1 + 0{,}0000001)$. Nêpơ đã tính toán trong 20 năm và cho ra đời vào năm 1614 bảng tính của mình dưới đầu đề «Mô tả bảng lôgarit kỳ lạ» với những điều giải thích tỉ mỉ về cách sử dụng. Cơ số của lôgarit là số hạng của cấp số nhân có lôgarit bằng $1$. Như vậy, cơ số của lôgarit trong bảng của Stiphen là $2$, trong bảng của Nêpơ là $(1 + 0{,}0000001)^{10000000}$.

Bảng lôgarit thập phân với cơ số $10$ xuất hiện năm 1620, do một nhà toán học người Anh là Hăngri Bơrích (1556–1630), bạn của Nêpơ lập nên. Đó là bảng lôgarit thập phân $14$ chữ số của các số từ $1$ đến $20000$ và từ $90000$ đến $100000$. Công trình do Bơrích bắt đầu được một nhà toán học người Hà Lan là Anđrian Blắc tiếp tục và hoàn thiện. Bơrích cho ra đời vào năm 1628 bảng lôgarit thập phân $10$ chữ số của các số từ $1$ đến $100000$.

Như vậy trong khoảng thời gian một vài chục năm ở các nước khác nhau các nhà toán học, kỹ thuật khác nhau đã sáng tạo ra một phương tiện tính toán mới có hiệu quả dưới dạng các bảng lôgarit. Sự lao động kiên trì trong nhiều năm để sáng tạo ra các bảng lôgarit đã được các nhà toán học đánh giá rất cao. Nhà toán học kiêm thiên văn học nổi tiếng Laplaxơ người Pháp nêu rằng sự phát minh ra lôgarit đã kéo dài đời sống của con người, với ý nghĩa là đời sống này không phải tính bằng số năm đã sống, mà tính bằng số công trình đã làm được trong đời sống đó!
