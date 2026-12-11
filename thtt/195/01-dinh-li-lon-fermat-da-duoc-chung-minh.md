---
layout: thtt_article
title: "Định lí lớn Fermat đã được chứng minh"
slug: "01-dinh-li-lon-fermat-da-duoc-chung-minh"
section: "Thời sự toán học"
author: "Hà Huy Khoái"
issue: 195
month: "9"
year: 1993
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/195/01-dinh-li-lon-fermat-da-duoc-chung-minh/
---

Mỗi lần mở tờ tạp chí *«Toán học và Tuổi trẻ»*, tôi lại thầm khâm phục Ban biên tập tạp chí đã chọn phương trình $x^n + y^n = z^n$ cho mục «Đề ra kì này»! Có lẽ nhiều người đều tin là «đề ra» đó sẽ được tồn tại vĩnh viễn! Vậy mà rất có thể Tòa soạn sẽ phải tìm một «đề ra» khác để thay thế, bởi vì...

Ngày 23 tháng 6 năm 1993 lịch sử Toán học ghi nhận một sự kiện quan trọng: *Nhà toán học người Anh Andrew Wiles công bố chứng minh Định lí lớn Fermat*. Có lẽ trong lịch sử toán học chưa từng có định lí nào được «chứng minh» nhiều lần đến thế. Vậy thì tại sao trong số hàng trăm «chứng minh» xuất hiện hàng ngày trên thế giới, chỉ có chứng minh của Wiles là được tất cả các tờ báo lớn của các nước đưa tin với những bài bình luận dài? Để hiểu được điều đó, không có cách gì khác hơn là tìm hiểu những tư tưởng chủ yếu trong chứng minh của Wiles. Mục đích của bài viết nhỏ này là trình bày cho những độc giả không chuyên hiểu được phần nào những tư tưởng đó. Để các bạn thông cảm ít nhiều với khó khăn của người viết, xin được trích lời của Ribet, nhà toán học nổi tiếng người Mỹ, khi trả lời phỏng vấn của tờ *«Nữu Ước thời báo»*: «Có lẽ khoảng một phần nghìn các nhà toán học trên thế giới hiểu được chứng minh của Wiles».

Chứng minh mà chúng ta định tìm hiểu là sự kết thúc một chặng đường dài của hơn 3 thế kỉ, và có thể cũng là sự mở đầu của nhiều thế kỉ tiếp theo. Ta hãy dành ít phút để nhìn lại lịch sử bài toán nổi tiếng này.

Nhiều tài liệu cho rằng, Fermat công bố định lí của mình năm 1637. Tuy nhiên cho đến nay, người ta chỉ được biết đến định lí đó qua bản di cảo của Fermat do con trai ông công bố năm 1670, 5 năm sau khi Fermat qua đời. Fermat phát biểu định lí của mình bằng tiếng Latinh, có thể dịch như sau: *«Biểu diễn một lũy thừa bậc ba dưới dạng tổng hai lũy thừa bậc ba, một lũy thừa bậc bốn dưới dạng tổng hai lũy thừa bậc bốn, và cứ như thế đến vô hạn, điều đó không thể làm được. Tôi tìm được một chứng minh rất bất ngờ của sự kiện này, tiếc rằng lề sách này không đủ chỗ để ghi»*. Cuốn sách mà Fermat định viết chứng minh của mình bên lề là cuốn *«Số học»* của Diophant, ngày nay đã thất truyền.

Cái «lề sách bé nhỏ» và «chứng minh bất ngờ» của Fermat đã làm đau đầu 3 thế kỉ toán học. Sau chừng một thế kỉ thất bại trong việc tìm lại «chứng minh bỏ quên» đó, các nhà toán học đã tin rằng trong thực tế không tồn tại chứng minh sơ cấp với những công cụ của toán học thời kì Fermat. Chỉ những nhà toán học «nghiệp dư» là vẫn tiếp tục công cuộc tìm kiếm cho đến tận hôm nay. Niềm tin của họ vào Fermat lớn hơn các nhà toán học chuyên nghiệp, có thể một phần vì bản thân Fermat cũng là một nhà toán học nghiệp dư: ông là một luật sư ở Toulouse, một thành phố miền Nam nước Pháp.

Khi đã hầu như tin chắc rằng không thể có chứng minh sơ cấp cho định lí Fermat, các nhà toán học bắt đầu xây dựng những cấu trúc tổng quát để từ đó suy ra định lí Fermat như một trường hợp riêng. Định lí Fermat đã thực sự trở thành động lực, mục tiêu cho một thời kì mới của Số học: thời kì «công nghiệp hóa», trong đó các kết quả cũ được nhìn nhận dưới ánh sáng mới, chúng không còn là những sự kiện riêng rẽ, mà là hệ quả của những lí thuyết mới. Có thể nói rằng, Định lí Fermat chính là «con gà đẻ trứng vàng» của toán học hiện đại.

Trong số những quả trứng vàng mà con gà Fermat đẻ ra, trước tiên phải kể đến lí thuyết của Kummer. Tư tưởng chủ yếu của lí thuyết đó là như sau. Xét phương trình

$$x^n + y^n = z^n.$$

Hiển nhiên là ta chỉ cần xét trường hợp $n$ là số nguyên tố. Hơn nữa, nếu $(x, y, z)$ là một nghiệm của phương trình và $\zeta$ là một căn bậc $n$ của đơn vị thì rõ ràng $(\zeta x, \zeta y, \zeta z)$ cũng sẽ là một nghiệm. Vì thế, để đưa ra một cấu trúc chung trong đó chứa đựng các nghiệm của phương trình Fermat, ta có thể xét «mở rộng» $\mathbb{Q}(\zeta)$ của trường các số hữu tỉ, tức là tập hợp các số hữu tỉ cùng với căn bậc $n$ của đơn vị. Với những $n$ khác nhau, trường $\mathbb{Q}(\zeta)$ nhận được có những tính chất khác nhau. Từ đó tìm được những điều kiện đối với $n$ để phương trình Fermat vô nghiệm. Những số nguyên tố $n$ thỏa mãn điều kiện đó được gọi là *số nguyên tố loại 1*. Chứng minh định lí Fermat được đưa về việc chứng minh rằng mọi số nguyên tố đều là số nguyên tố loại 1. Cho đến nay, bằng những máy tính hiện đại, người ta xác định được rằng các số nguyên tố nhỏ hơn $150\,000$ là số nguyên tố loại 1. Tuy nhiên ngay câu hỏi số các số nguyên tố loại 1 là hữu hạn hay vô hạn vẫn còn chưa được trả lời.

«Quả trứng vàng» thứ hai của con gà Fermat là lí thuyết Độ cao (*Theory of Heights*) của Arakelov–Faltings. Có thể hình dung một cách «ngây thơ» về lí thuyết này như sau. Nếu như «độ phức tạp» của một phương trình đại số được đo bằng bậc của phương trình thì độ phức tạp của một phương trình số học (hệ số nguyên) phụ thuộc vào cấu trúc của tập hợp nghiệm của nó. Để đo độ phức tạp này người ta xét tập hợp các nghiệm như tập hợp các điểm của một đường cong. Một nghiệm nguyên của phương trình là một điểm của đường cong với tọa độ nguyên. Từ đó có thể thấy rằng, phương trình bậc nhất $x + y = z$ và phương trình bậc hai $x^2 + y^2 = z^2$ có vô số nghiệm nguyên. «Độ cao» của một phương trình số học là «độ cao» của đường cong ứng với phương trình đó. «Đường cong Fermat» thuộc vào lớp các đường cong «giống $\ge 2$». Năm 1983, nhà toán học Đức Faltings chứng minh rằng, trên các đường cong giống $\ge 2$ chỉ tồn tại hữu hạn điểm tọa độ hữu tỉ. Có thể thấy ngay một hệ quả của kết quả đó: phương trình Fermat, nếu có nghiệm thì số nghiệm cũng chỉ là hữu hạn. Với định lí này, Faltings đã nhận được giải thưởng Fields (tương đương giải thưởng Nôben). Sau công trình của Faltings, nhiều người hi vọng rằng lí thuyết độ cao là con đường dẫn đến chứng minh định lí Fermat. Cho đến ngày 23 tháng 6 năm 1993...

Nhưng để hiểu được sự kiện của ngày 23, cần phải đi ngược thời gian, đến hội nghị quốc tế năm 1955 họp tại Kyoto. Tại hội nghị đó, Taniyama đã đưa ra giả thuyết về một đối tượng toán học, được gọi là *đường cong elliptic*. Đó là các đường cong khá đơn giản, được cho bởi phương trình:

$$y^2 = x^3 + a_1 x^2 + a_2 x + a_3,$$

thỏa mãn điều kiện «không có điểm kì dị». Các đường cong elliptic đã có mặt từ lâu trong toán học, tuy vậy ít ai nghĩ rằng nó liên quan đến bài toán Fermat. Lí do rất rõ ràng, đường cong elliptic là đường cong «giống $1$», trong khi đường cong Fermat có giống $\ge 2$. Mục tiêu của chúng ta là chứng minh đường cong Fermat không có điểm nguyên, trong khi đường cong elliptic lại có vô số điểm như vậy! Các «thông tin số học» của đường cong elliptic được cho bởi «$L$-hàm» của nó. Taniyama đoán rằng các $L$-hàm của đường cong elliptic phải thỏa mãn một số tính chất mà sau này Weil chính xác hóa dưới tên gọi «đường cong Weil».

**Giả thuyết Taniyama–Weil:** *Mọi đường cong elliptic đều là đường cong Weil.*

Người đầu tiên có tư tưởng gắn việc chứng minh định lí Fermat với lí thuyết các đường cong elliptic là nhà toán học Đức G. Frey. Điều hết sức thú vị là tư tưởng đó lại vô cùng đơn giản! Giả sử định lí Fermat không đúng, khi đó tồn tại số nguyên tố $n$ và các số nguyên $a, b, c$ khác $0$ sao cho

$$a^n + b^n = c^n.$$

Xét đường cong elliptic cho bởi phương trình

$$y^2 = x(x - a^n)(x + b^n).$$

Frey nghiên cứu rất kĩ đường cong này và đưa ra nhận xét rằng nó rất khó tồn tại! Nhận xét đó được «cụ thể hóa» như sau trong định lí của Ribet (1986):

**Định lí Ribet:** *Đường cong elliptic Frey nếu tồn tại thì nó không phải là đường cong Weil.*

Như vậy, nếu chứng minh được giả thuyết Taniyama–Weil thì ta cũng chứng minh được định lí Fermat, bởi vì nếu định lí Fermat không đúng thì sẽ lập tức tìm được một đường cong elliptic không phải là đường cong Weil (theo cách xây dựng của Frey), trái với giả thuyết Taniyama–Weil.

Trong hội nghị quốc tế về biểu diễn Galois $p$-adic, $L$-hàm và các dạng modular họp tại Cambridge (Anh) từ 21 đến 25 tháng 6 năm 1993, A. Wiles đăng kí một báo cáo, chia làm 3 buổi. Trong buổi đầu tiên, như thường lệ, thính giả ngồi nghe một cách lịch sự. Sang buổi thứ hai, người ta bắt đầu xôn xao vì những kết quả quá «mạnh». Báo cáo thứ ba diễn ra trong một hội trường chật ních, vì người ta linh cảm thấy một cái gì đó rất trọng đại sắp xảy ra. Và Wiles đã không để thính giả phải thất vọng: cuối báo cáo của mình, ông công bố chứng minh giả thuyết Taniyama–Weil cho các đường cong elliptic «nửa ổn định». May thay, đường cong elliptic Frey nếu tồn tại thì nó là đường cong nửa ổn định, nghĩa là Wiles đã chứng minh được định lí Fermat! Ngay lập tức, tin về chứng minh của Wiles được thông báo khắp thế giới, và hầu hết các báo hàng ngày đã đưa tin đó vào ngày hôm sau. Không ai có thể khẳng định chắc chắn rằng chứng minh của Wiles là hoàn toàn đúng, vì mọi nhà toán học đều có thể mắc sai lầm! Bắt đầu từ tháng 9 năm nay, nhiều trung tâm toán học lớn trên thế giới sẽ tổ chức hội thảo dài ngày để kiểm tra chứng minh của Wiles. Tuy nhiên hầu hết các chuyên gia lớn nhất của lĩnh vực này cho rằng nếu Wiles phạm sai lầm nào đó trong chứng minh thì sai lầm đó cũng chỉ mang tính chất «kĩ thuật». Con đường chứng minh của Wiles đầy tính thuyết phục, vì nó là kết quả của những lí thuyết được xây dựng vững chắc của toán học hiện đại, là sự đúc kết những thành tựu của nhiều nhà toán học lớn. Để vươn đến kết quả kì diệu này, Wiles đã «đứng trên vai những người khổng lồ». Người viết bài này rất mong các bạn đọc trẻ tuổi của tạp chí *«Toán học và Tuổi trẻ»* cũng sẽ đứng lên vai những người khổng lồ để có thể vươn đến những tầm cao tưởng chừng không với tới được. Chỉ nên nhớ một điều: để có thể trèo lên vai những người khổng lồ, các bạn cũng cần cố gắng để đạt đến tầm cao nào đó!

Cuối cùng xin có vài lời an ủi cho những bạn lo xa: định lí Fermat đã được chứng minh rồi, có phải như thế là chú gà đẻ trứng vàng đã bị làm thịt? Rất may là con gà đó đã kịp ấp ổ trứng của mình suốt 3 thế kỉ, và bây giờ chúng ta đã có cả một đàn gà đẻ trứng vàng!
