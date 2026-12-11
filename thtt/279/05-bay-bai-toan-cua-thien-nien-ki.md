---
layout: thtt_article
title: "Bảy bài toán của thiên niên kỉ"
slug: "05-bay-bai-toan-cua-thien-nien-ki"
section: "Giới thiệu về toán học cao cấp"
author: "Hà Huy Khoái (Viện Toán học)"
issue: 279
month: "09"
year: 2000
magazine_pages: "6–8"
pages: "6–8"
lang: vi
permalink: /thtt/279/05-bay-bai-toan-cua-thien-nien-ki/
---

Trong phiên họp ngày 24/5/2000 tại Paris, Viện Toán học Clêi (Clay) ở Kembritgiơ (Cambridge) (Massachusetts, Mỹ) công bố «Bảy bài toán của thiên niên kỉ» và lập một Quỹ gồm bảy triệu đôla Mỹ để thưởng cho những người giải được bảy bài toán đó (mỗi bài một triệu). Để giúp bạn đọc báo *Toán học và Tuổi trẻ* hiểu thêm những vấn đề toán học của thiên niên kỉ mới, tôi xin giới thiệu vắn tắt nội dung của bảy bài toán. Phải nói ngay rằng, các bài toán đều thuộc những lĩnh vực hiện đại của toán học, để hiểu được chúng, cần phải có những kiến thức rất sâu và phong phú về nhiều ngành khác nhau của toán học hiện đại. Vì thế, bài viết nhỏ này chỉ có thể giới thiệu hết sức sơ lược những ý tưởng chính của các bài toán.

## I. $P = NP$ hay $P \ne NP$

Xin bạn chớ vội vàng «giản ước» $P$ ở hai vế! Đó chỉ là cách viết một bài toán nổi tiếng đặt ra bởi Stêphen Cuc (Stephen Cook) năm 1971. Ta thử hình dung lấy hai số nguyên tố đủ lớn (khoảng $100$ chữ số) rồi nhân với nhau. Với một máy tính điện tử, các bạn làm bài toán đó không lâu lắm. Bài toán nói trên thuộc lớp những bài toán mà tồn tại một thuật toán để giải nó với thời gian là một *đa thức* của đầu vào (*input*). Ta kí hiệu **P** là lớp các bài toán như vậy. Bây giờ, các bạn thử giữ bí mật hai số đã dùng để nhân với nhau và công bố tích của chúng. Khi đó, với máy tính điện tử và những thuật toán đã biết, người ta có thể phải mất hàng tỉ năm mới tìm lại được hai số ban đầu! Như vậy, bài toán phân tích một số nguyên ra thừa số nguyên tố không thuộc lớp **P**. Nguyên nhân của điều đó là, thuật toán xác định một số có phải là nguyên tố hay không bằng cách dùng sàng Ơratôxten không thuộc lớp **P** (ta sẽ còn trở lại điều này trong một số bài toán sau). Tuy nhiên, có những thuật toán xác suất (thuật toán không tất định) làm được việc đó với thời gian đa thức (các bạn có thể tìm hiểu thêm về vấn đề này, và về các bài toán số III và VII sẽ trình bày sau đây, trong cuốn sách của tác giả bài này: *Nhập môn số học thuật toán*, NXB Khoa học 1997).

Bài toán **P** và **NP** có thể phát biểu như sau: *phải chăng một bài toán có thể giải được bằng một thuật toán không tất định đa thức (bài toán thuộc lớp NP) thì cũng giải được bằng một thuật toán (tất định) đa thức (tức là cũng thuộc lớp P)?*

Bài toán trên có vai trò hết sức quan trọng trong khoa học máy tính, lí thuyết độ phức tạp tính toán và lí thuyết mật mã. Hầu hết các nhà toán học tin rằng $P \ne NP$.

## II. Giả thuyết Poincaré

Ta thử lấy một quả cầu và vẽ trên đó một đường cong. Dù đường cong đã vẽ thế nào thì ta cũng có thể «nén liên tục» (không làm đường cong bị đứt) cho đến khi nó chỉ còn là một điểm (trong suốt quá trình nén, đường cong luôn nằm trên mặt cầu). Với đường cong vẽ trên chiếc nhẫn (hình xuyến) thì không phải bao giờ cũng làm được điều đó. Chẳng hạn, không thể nén liên tục một đường cong chạy bao quanh chiếc nhẫn thành một điểm. Ta nói rằng, mặt cầu *đơn liên*, còn mặt xuyến thì *không đơn liên*.

Năm 1904 Hăngri Poăngcarê (Henri Poincaré) phát biểu giả thuyết sau đây: *mọi đa tạp ba chiều (ta tạm hiểu đa tạp 3 chiều là một khối hình học trơn, tức là không gồ ghề, trong không gian 3 chiều) đơn liên compắc và không có biên, đều đồng phôi với mặt cầu ba chiều (tức là có thể ánh xạ một đối một liên tục hai chiều đa tạp đó lên mặt cầu ba chiều).*

Bài toán trên được rất nhiều nhà toán học lớn quan tâm, trong đó có nhiều người đã từng được Giải thưởng Phin (Fields) (tương tự như giải Nôben (Nobel), nhưng giành cho các nhà toán học) như S. Smên (S. Smale), W.P. Thơcstơn (W.P. Thurston), S. Nôvicôp (S. Novikov). Tuy nhiên, cho đến nay, họ chỉ giải được bài toán trong không gian với chiều từ $4$ trở lên. Thế mới hay, các bài toán đặt cho không gian $3$ chiều mà chúng ta đang sống vẫn là khó nhất!

## III. Giả thuyết Riemann

Toàn tập công trình của nhà toán học Đức Riơman (B. Riemann 1826–1866) in thành một cuốn sách chỉ dày khoảng gần $400$ trang. Vậy mà tên của ông được nhắc đến hầu như trong mọi ngành của toán học hiện đại. *Giả thuyết Riemann* được xem là một trong những bài toán lớn nhất của toán học. Trước hết ta xét *Hàm zêta Riemann* định nghĩa bởi đẳng thức sau đây:
$$\zeta(s) = \sum_{n=1}^{\infty} \frac{1}{n^s}.$$
Dễ thấy rằng, chuỗi nói trên hội tụ với các số phức $s$ có phần thực lớn hơn $1$. Như vậy, hàm zêta Riemann xác định trên nửa mặt phẳng nằm bên phải đường thẳng $\operatorname{Re}(s) = 1$ ($\operatorname{Re}$ là kí hiệu phần thực của số phức). Sau đó nhờ phương trình hàm mà hàm zêta Riemann thỏa mãn, ta xác định được nó trên toàn mặt phẳng phức (trừ tại $s = 1$, và hàm có giới hạn vô cùng khi $s$ dần đến $1$). Có thể chứng minh rằng, hàm zêta Riemann bằng $0$ tại các giá trị $s = -2k$ (với mọi $k$ nguyên dương).

Giả thuyết Riemann nói rằng, ngoài các điểm đó ra, *mọi điểm khác tại đó hàm zêta Riemann bằng $0$ đều có phần thực bằng $1/2$*. Nói cách khác, mọi *không điểm* khác của hàm zêta Riemann đều nằm trên đường thẳng $\operatorname{Re}(s) = 1/2$. Bằng máy tính, người ta đã kiểm tra được là giả thuyết đúng đối với $1{.}500{.}000{.}000$ (một tỉ rưỡi) *không điểm* của hàm zêta! Tuy nhiên, giả thuyết trên vẫn là một thách thức cho toán học của thiên niên kỉ mới.

Có lẽ cũng cần giải thích đôi điều để các bạn hình dung được tại sao hàm zêta Riemann lại quan trọng như thế đối với toán học. Không khó khăn gì, ta chứng minh được đẳng thức sau đây, gọi là *tích Ơle* (Euler) (các bạn hãy tự làm như là bài tập):
$$\zeta(s) = \prod \frac{1}{1 - \dfrac{1}{p^s}},$$
trong đó tích được lấy trên tập hợp mọi số nguyên tố $p$. Chính vì công thức trên mà hàm zêta Riemann tìm thấy rất nhiều ứng dụng khác nhau trong lí thuyết số. Chẳng hạn, dùng hàm zêta Riemann người ta chứng minh được Định lí Đirichlê (Dirichlet) về sự tồn tại vô hạn số nguyên tố trong cấp số cộng mà số hạng đầu và công sai nguyên tố cùng nhau. Nếu giả thuyết Riemann là đúng, ta sẽ có công thức khá chính xác để mô tả luật phân bố số nguyên tố, và từ đó đánh giá được thời gian (độ phức tạp) của thuật toán phân tích số nguyên ra thừa số nguyên tố. Như đã nói trong phần giới thiệu bài toán I, điều này rất quan trọng trong lí thuyết và ứng dụng.

## IV. Lí thuyết Yang-Mills

Nếu như trong thế giới vĩ mô có các định luật Niutơn (Newton) của cơ học cổ điển thì trong thế giới các hạt cơ bản (thế giới vi mô) có tác động của các định luật của vật lí lượng tử. Cách đây gần nửa thế kỉ, hai nhà toán học Yâng (Yang) và Min (Mills) phát hiện ra rằng vật lí lượng tử chứa đựng mối quan hệ hết sức chặt chẽ giữa vật lí các hạt cơ bản và toán học của một số đối tượng hình học (các phân thớ,...). Họ đưa ra phương trình nổi tiếng dưới tên gọi Phương trình Yang-Mills, nhờ đó tiên đoán được nhiều hiện tượng trong vật lí các hạt cơ bản. Nhiều tiên đoán trong số đó đã được chứng minh bằng thực nghiệm tại các phòng thí nghiệm về vật lí năng lượng cao ở Anh, Mỹ, Pháp, Nhật... Tuy nhiên, cho đến nay, người ta chưa tìm được cách giải phương trình Yang-Mills sao cho thỏa mãn được hai điều kiện: vừa bảo đảm tính chính xác toán học, vừa mô tả được các hạt có khối lượng (hạt nặng). Đây không phải là lần đầu tiên mà một lí thuyết chưa thật «chặt chẽ» về toán học lại có ứng dụng trong vật lí. Đặc biệt, các nhà vật lí thường dùng giả thiết «khe khối lượng» để giải thích sự «không nhìn thấy được» của các hạt quắc (*quarks*). Điểm đặc biệt của các hạt «quarks» là khi chúng càng xa nhau, lực tương tác giữa chúng càng mạnh, và cho đến nay, người ta chưa thể tạo ra đủ năng lượng cần thiết để tách chúng rời nhau (như vậy, các hạt «quarks» luôn ở rất gần nhau, và các nhà vật lí gọi là «hạt quarks cầm tù»). Những hiện tượng vật lí này chưa có được sự mô tả chính xác toán học. Để đạt được tiến bộ nào đó trong vấn đề này, có lẽ phải cần đến những tư tưởng mới cả trong toán học và vật lí.

## V. Giả thuyết Hodge

Để nghiên cứu một đối tượng hình học phức tạp, ngay từ thế kỉ 19 người ta đã biết cách làm như sau: «dán» thêm vào nó một hình đơn giản để thu được một đối tượng hình học dễ khảo sát hơn hình ban đầu. Tuy nhiên, trong nhiều trường hợp, để thu được một đối tượng hình học đơn giản đến mức ta có công cụ nghiên cứu chúng, những đối tượng phải dùng để dán lại quá phức tạp! Giả thuyết Hotgiơ (Hodge) nói rằng, trong một số trường hợp rất quan trọng của toán học, các đối tượng dùng để dán có thể được biểu diễn qua các đối tượng khá đơn giản. Có thể nói chi tiết hơn một chút như sau.

Xét các bộ $n+1$ số $(x_1, \dots, x_{n+1})$ thỏa mãn hệ phương trình $P_k(t_1, \dots, t_{n+1}) = 0$, $k = 1, \dots, m$, trong đó $P_k$ là các đa thức thuần nhất, tức là các đa thức mà mỗi đơn thức của nó có bậc như nhau. Tập hợp các nghiệm của hệ phương trình như vậy lập thành một *đa tạp đại số xạ ảnh trong không gian xạ ảnh $n$ chiều*. Nếu đa tạp đại số đó «khá trơn tru» thì ta nói nó là *đa tạp không kì dị*. Để nghiên cứu các đa tạp đại số xạ ảnh, ta thường dùng các *chu trình Hodge* để «dán». Các chu trình Hodge được thể hiện qua một đối tượng mà ta gọi là phần tử của nhóm đối đồng điều hệ số hữu tỉ.

Giả thuyết Hodge nói rằng, *trên các đa tạp đại số xạ ảnh không kì dị, mỗi chu trình Hodge là tổ hợp tuyến tính của các chu trình đại số* (thể hiện qua phần tử của nhóm đối đồng điều hệ số nguyên, tức là các đối tượng đơn giản hơn chu trình Hodge).

## VI. Sự tồn tại và tính trơn của nghiệm phương trình Navier-Stokes

Phương trình Naviê-Stôcơ (Navier-Stokes) là phương trình vi phân đạo hàm riêng dùng để mô tả hiện tượng sóng. Chẳng hạn, dùng phương trình đó, ta có thể mô tả được chuyển động của nước bao quanh một con tàu đang chạy, chuyển động của luồng khí bao quanh một máy bay đang bay. Phương trình đó được viết như sau (với các bạn đang học phổ thông, chưa làm quen với đạo hàm riêng thì có thể hiểu kí hiệu $\partial$ dùng để chỉ việc lấy đạo hàm của một hàm nhiều biến theo một biến nào đó, khi xem các biến khác là cố định):
$$\frac{\partial}{\partial t} u_i + \sum_{j=1}^n u_j \frac{\partial u_i}{\partial x_j} = \nu \Delta u_i - \frac{\partial p}{\partial x_i} + f_i(x, t) \quad (x \in \mathbb{R}^n, t > 0) \qquad (1)$$
$$\operatorname{div} u = \sum_{j=1}^n \frac{\partial u_j}{\partial x_j} = 0 \quad (x \in \mathbb{R}^n, t > 0). \qquad (2)$$

Mặc dù phương trình Navier-Stokes đã được biết đến từ thế kỉ XIX, cho đến nay, hiểu biết của con người về phương trình này vẫn còn rất hạn chế. Trong trường hợp hai chiều ($n = 2$), người ta đã chứng minh được sự tồn tại nghiệm trơn (tức là có thể lấy đạo hàm) của phương trình Navier-Stokes. Tuy nhiên, trong trường hợp $3$ chiều, sự tồn tại nghiệm như vậy vẫn còn là vấn đề mở, ngay cả trong trường hợp đơn giản ($\nu = 0$) (phương trình Euler). Các bạn thấy đấy, cái khó nhất vẫn lại nằm trong không gian $3$ chiều!

## VII. Giả thuyết Birch và Swinnerton-Dyer

Các bạn có thể xem các điểm của đường parabôn $y = x^2$ như các nghiệm $(x, y)$ của phương trình $y - x^2 = 0$. Nói chung, ta xem một đa thức hai biến $P(x, y)$ xác định một đường cong $C$. Nếu các hệ số của đa thức là các số hữu tỉ thì ta có thể nói đến các nghiệm hữu tỉ của nó, tức là các *điểm hữu tỉ* của đường cong. Sự tồn tại nghiệm hữu tỉ của một đa thức phụ thuộc vào một đặc trưng hình học của đường cong tương ứng, gọi là *giống* của đường cong. Trường hợp giống của đường cong bằng $0$ khá đơn giản. Nếu đường cong có giống lớn hơn hay bằng $2$ thì nó chỉ có hữu hạn điểm hữu tỉ. Đó là nội dung của định lí Phônting (Faltings) nổi tiếng (xem bài *Định lí Fermat đã được chứng minh*, THTT, 1993). Đối với các đường cong có giống bằng $1$, cho đến nay chưa có phương pháp chung nào để xác định một đường cong đã cho là có hay không có điểm hữu tỉ. Khi $C$ có điểm hữu tỉ thì $C$ được gọi là *đường cong elliptic* và tập hợp các điểm của nó có cấu trúc của nhóm aben. Nhiều tính chất của đường cong elliptic được thể hiện qua $L$-chuỗi $L(C, s)$ của nó (đó là một chuỗi xác định hoàn toàn tương tự như hàm zêta Riemann. Xem *Nhập môn số học thuật toán*).

Giả thuyết Bơch (Birch) và Suynnơtơn-Đaiơ (Swinnerton-Dyer) nói rằng *hạng của nhóm các điểm hữu tỉ của đường cong elliptic bằng bội của không điểm của $L$-chuỗi tương ứng tại $s = 1$*. Đặc biệt đường cong có vô hạn điểm hữu tỉ khi và chỉ khi $L$-chuỗi tương ứng bằng $0$ tại điểm $s = 1$.

Giả thuyết Birch và Swinnerton-Dyer quan trọng đối với toán học chính vì vai trò của đường cong elliptic trong các vấn đề khác nhau. Ta nhắc lại rằng, đường cong elliptic chính là công cụ chủ yếu để chứng minh Định lí lớn Fermat. Gần đây, đường cong elliptic cũng tham gia vào việc thiết lập các hệ mật mã khóa công khai. Mặt khác, nếu giả thuyết Birch và Swinnerton-Dyer đúng thì ta cũng có thể giải được bài toán mở đã được đặt ra hàng trăm năm trước: *tìm tất cả các số nguyên $n$ sao cho tồn tại tam giác vuông với số đo các cạnh là số hữu tỉ và số đo diện tích bằng $n$*.
