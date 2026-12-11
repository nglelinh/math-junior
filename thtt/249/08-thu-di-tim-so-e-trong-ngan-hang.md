---
layout: thtt_article
title: "Thử đi tìm số e... trong ngân hàng"
slug: "08-thu-di-tim-so-e-trong-ngan-hang"
section: "Toán học và đời sống"
author: "Hoàng Chúng (TP Hồ Chí Minh)"
issue: 249
month: "03"
year: 1998
magazine_pages: "16–17"
pages: "16–17"
lang: vi
permalink: /thtt/249/08-thu-di-tim-so-e-trong-ngan-hang/
---

Trong toán học, có ba hằng số rất quan trọng là $\pi$, $i$, và $e$. Mọi người đều quen thuộc với $\pi = 3{,}14159\dots$ và biết ít nhiều chuyện thú vị về hằng số này. Số $i = \sqrt{-1}$ là đơn vị ảo; mọi số phức có thể viết dưới dạng $a + bi$, trong đó $a, b$ là hai số thực (số thực là trường hợp đặc biệt của số phức khi $b = 0$); ngày nay khó mà hình dung nổi sự phát triển nhiều ngành của toán học mà không có số $i$.

Còn số $e$? Các bạn lớp 11 có thể biết rằng $e = 2{,}71828\dots$ là giới hạn của dãy số $(1 + 1/n)^n$ khi $n$ tăng vô cùng:
$$e = \lim_{n \to \infty} (1 + 1/n)^n = 2{,}71828\dots$$
$e$ là một số vô tỉ, hơn nữa là một số siêu việt (không là nghiệm của bất kì đa thức có hệ số nguyên nào). Bảng sau đây cho một số giá trị gần đúng của $e$ (bạn có thể kiểm tra lại, nhờ một máy tính bỏ túi, loại máy khoa học):

| $n$ | $(1 + 1/n)^n$ |
|---:|---:|
| $1$ | $2{,}000$ |
| $2$ | $2{,}25000$ |
| $5$ | $2{,}48832\dots$ |
| $10$ | $2{,}59374\dots$ |
| $100$ | $2{,}70481\dots$ |
| $250$ | $2{,}71286\dots$ |
| $1000$ | $2{,}71688\dots$ |
| $7500$ | $2{,}71810\dots$ |
| $10000$ | $2{,}71815$ |
| $100000$ | $2{,}71825\dots$ |
| $150000$ | $2{,}71827$ |

Với $n = 100$, $n = 1000$, $n = 10000$, ta có giá trị gần đúng của $e$, chính xác tương ứng đến $1, 2, 3$ chữ số thập phân.

Điều thú vị là giữa ba hằng số $\pi, i, e$ có hệ thức Euler sau đây:
$$e^{2\pi i} = 1,$$
và cả ba kí hiệu $\pi, i, e$ đều do nhà toán học vĩ đại L. Euler (1707–1783) đưa ra.

Số $e$ có vai trò quan trọng trong nhiều lĩnh vực của toán học và cả khoa học khác. Ở trường phổ thông, chúng ta đã biết đến vai trò của lôgarit cơ số $e$.

Sau đây, ta tìm hiểu sự xuất hiện số $e$ trong một việc quen thuộc là **gửi tiền tiết kiệm vào ngân hàng**.

Trong ngân hàng, có hai cách tính lãi tiền gửi tiết kiệm: *lãi đơn* và *lãi kép*. Giả sử lãi suất là $r$ / đơn vị thời gian (đơn vị thời gian có thể là năm, tháng, ngày...). Nếu tính lãi đơn thì cứ $1$ đồng gửi tiết kiệm, sau $k$ đơn vị thời gian ta sẽ được:
$$1 + k \cdot r.$$
Nếu tính lãi kép thì tiền lãi sau mỗi đơn vị thời gian được gộp vào vốn để tính lãi cho đơn vị thời gian tiếp sau đó, vì vậy sau $k$ đơn vị thời gian, với mỗi đồng gửi tiết kiệm, ta sẽ được:
$$(1 + r)^k = (1 + 1/n)^k \qquad (*) \quad \text{với } r = 1/n.$$
Trong trường hợp $k = n$ thì $(*)$ cho ta $(1 + 1/n)^n$.

Hiện nay, nếu ta gửi tiền tiết kiệm theo *thể thức có kì hạn* ($3$ tháng, $6$ tháng...) thì ta sẽ được lãi đơn (theo $3$ tháng). Nếu lãi suất là $0{,}8\%$/tháng ($0{,}8\% = 0{,}008 = 1/125$) thì gửi $1$ đồng sau $3$ tháng ta sẽ có được số tiền cả vốn lẫn lãi là:
$$1 + 3 \cdot 0{,}008 = 1 + 3/125.$$

Nếu ta gửi tiền tiết kiệm theo *thể thức không kì hạn* thì ta sẽ được *lãi kép theo tháng và lãi đơn theo ngày*, với số ngày dôi ra chưa đủ tháng. Giả sử lãi suất là $0{,}4\%$/tháng ($0{,}4\% = 0{,}004 = 1/250$). Với $1$ đồng tiền gửi, sau $3$ tháng, theo $(*)$ ta có được số tiền cả vốn lẫn lãi là:
$$(1 + 0{,}004)^3 = (1 + 1/250)^3.$$
Nếu gửi $3$ tháng $12$ ngày thì với $12$ ngày sau, số tiền $(1 + 1/250)^3$ được tính lãi đơn theo ngày, lãi suất là $1 : (250 \times 30)$ / ngày.

Nếu ta gửi tiền tiết kiệm không kì hạn, với tiền lãi mỗi tháng là $0{,}4\% = 1/250$, thì sau $250$ tháng ta có được số tiền:
$$(1 + 1/250)^{250} = 2{,}71286\dots$$
tức là **xấp xỉ $e$ đồng** (chính xác đến $2$ chữ số thập phân).

Bây giờ, giả sử cùng với lãi suất $0{,}4\%$/tháng:
- Nếu ngân hàng *trả lãi kép theo ngày* (coi mỗi tháng có $30$ ngày, mỗi ngày tính lãi $0{,}004/30 = 1/7500$) thì sau $7500$ ngày ($250$ tháng) ta có số tiền:
$$(1 + 1/7500)^{7500} = 2{,}71810\dots$$
tức là **gần hơn $e$ đồng** (chính xác đến $3$ chữ số thập phân).
- Nếu ngân hàng *trả lãi kép theo giờ*, tiền lãi mỗi giờ là $1/(7500 \times 24) = 1/180000$ *(bản in gốc ghi $1/(750 \times 24) = 1/150000$)*, với $150000$ giờ ta có $(1 + 1/150000)^{150000} = 2{,}71827\dots$
- Nếu *trả lãi kép theo giây* (tiền lãi mỗi giây là $1/(150000 \times 60 \times 60) = 1/540000000$) thì sau $540000000$ giây ($250$ tháng), ta có số tiền càng gần hơn đến $e$ đồng:
$$(1 + 1/540000000)^{540000000} = 2{,}71828\dots$$

Từ đó, có thể hình dung rằng nếu được trả lãi kép liên tục với lãi suất $0{,}4\%$/tháng ($0{,}4\% = 1/250$) thì sau $250$ tháng, ta có số tiền:
$$(1 + 1/n)^n \quad \text{với } n \to \infty,$$
tức là có đúng $e$ đồng.

Tổng quát, dễ thấy rằng *nếu ta gửi tiết kiệm $A$ đồng và được trả lãi kép liên tục với lãi suất $r$/tháng ($r = 1/n$) thì sau thời gian $t$ tháng ta sẽ được số tiền là:*
$$p = Ae^{rt} = Ae^{t/n}.$$
Trong thí dụ trên đây, $r = 0{,}4\% = 1/250$, do đó sau $250$ tháng ($t = 250$), ta có số tiền $p = Ae$.

Vì vậy, chúng ta hiểu vì sao số $e$ có khi được gọi là *hằng số ngân hàng*.
