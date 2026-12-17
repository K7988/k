// 이 파일을 config.js로 복사한 뒤 인증키를 넣으세요.
// config.js는 .gitignore에 들어 있어 저장소에 올라가지 않습니다.
// index.html과 같은 폴더에 두면 페이지를 열 때 자동으로 읽습니다.
window.APP_CONFIG = {
  vworldKey: '',     // 브이월드 인증키: 항공사진·지적도·용도지역 레이어, 필지·토지정보, 브이월드 3D
  naverKeyId: '',    // 네이버 클라우드 Maps Client ID: 네이버 지도·지적편집도·지오코딩
  sgisKey: '',       // SGIS 서비스 ID (consumer_key)
  sgisSecret: '',    // SGIS 보안 Key (consumer_secret)
  vworldDomain: 'http://localhost:8000'  // file://로 열 때 브이월드에 보낼 등록 도메인
};
